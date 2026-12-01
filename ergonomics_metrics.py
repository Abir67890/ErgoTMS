# -*- coding: utf-8 -*-

import math
from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass
class Keypoint:
    x: float
    y: float
    z: float = 0.0
    confidence: float = 1.0


def angle_3_points(a: Keypoint, b: Keypoint, c: Keypoint) -> float:
    v1 = (a.x - b.x, a.y - b.y, a.z - b.z)
    v2 = (c.x - b.x, c.y - b.y, c.z - b.z)

    dot = sum(v1[i] * v2[i] for i in range(3))
    n1 = math.sqrt(sum(v ** 2 for v in v1))
    n2 = math.sqrt(sum(v ** 2 for v in v2))

    if n1 == 0 or n2 == 0:
        return 0.0

    cos_theta = max(-1.0, min(1.0, dot / (n1 * n2)))
    return math.degrees(math.acos(cos_theta))


def niosh_rwl(
    H_cm: float,
    V_cm: float,
    D_cm: float,
    A_deg: float,
    FM: float,
    CM: float,
    LC: float = 23.0,
) -> Dict[str, float]:

    HM = 25 / max(H_cm, 25)
    VM = 1 - 0.003 * abs(V_cm - 75)
    DM = 0.82 + 4.5 / max(D_cm, 1)
    AM = 1 - 0.0032 * A_deg

    HM = max(0, min(HM, 1))
    VM = max(0, min(VM, 1))
    DM = max(0, min(DM, 1))
    AM = max(0, min(AM, 1))

    rwl = LC * HM * VM * DM * AM * FM * CM

    return {
        "RWL_kg": round(rwl, 2),
        "HM": HM,
        "VM": VM,
        "DM": DM,
        "AM": AM,
        "FM": FM,
        "CM": CM,
    }


def lifting_index(load_kg: float, rwl_kg: float) -> float:
    if rwl_kg <= 0:
        return float("inf")

    return round(load_kg / rwl_kg, 2)


def cardiac_cost_relative(
    hr_work: float,
    hr_rest: float,
    age: int,
) -> float:

    hr_max = 206 - 0.6 * age
    reserve = hr_max - hr_rest

    if reserve <= 0:
        return 0.0

    return round(((hr_work - hr_rest) / reserve) * 100, 2)


def posture_weighted_score(angles: Dict[str, float]) -> float:

    weights = {
        "trunk": 0.25,
        "neck": 0.15,
        "shoulder": 0.20,
        "elbow": 0.10,
        "wrist": 0.15,
        "knee": 0.15,
    }

    thresholds = {
        "trunk": 45,
        "neck": 30,
        "shoulder": 90,
        "elbow": 60,
        "wrist": 30,
        "knee": 60,
    }

    score = 0.0

    for joint, angle in angles.items():

        if joint not in weights:
            continue

        normalized = min(abs(angle) / thresholds[joint], 1.0)

        score += weights[joint] * normalized * 100

    return round(score, 2)


def classify_risk(score: float) -> str:

    if score < 30:
        return "Faible"

    if score < 55:
        return "Modéré"

    if score < 75:
        return "Élevé"

    return "Critique"


if __name__ == "__main__":

    print("=== TEST ERGOAI_TMS ===")

    shoulder = Keypoint(1, 2)
    elbow = Keypoint(2, 3)
    wrist = Keypoint(4, 3)

    angle = angle_3_points(shoulder, elbow, wrist)

    print(f"Angle coude : {angle:.2f}°")

    rwl_data = niosh_rwl(
        H_cm=35,
        V_cm=70,
        D_cm=40,
        A_deg=20,
        FM=0.95,
        CM=0.90,
    )

    print("\nRésultat NIOSH :")
    print(rwl_data)

    li = lifting_index(18, rwl_data["RWL_kg"])

    print(f"\nLifting Index : {li}")

    cardiac = cardiac_cost_relative(
        hr_work=125,
        hr_rest=70,
        age=30,
    )

    print(f"\nCoût cardiaque : {cardiac}%")

    posture = posture_weighted_score({
        "trunk": 40,
        "neck": 25,
        "shoulder": 80,
        "elbow": 50,
        "wrist": 20,
        "knee": 45,
    })

    print(f"\nScore posture : {posture}")

    print(f"Risque : {classify_risk(posture)}")
