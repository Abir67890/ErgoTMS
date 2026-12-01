
def analyze_frame(frame, context):

    keypoints = pose_extractor.detect(frame)

    angles = {
        "trunk": compute_trunk_angle(keypoints),

        "shoulder": angle_3_points(
            keypoints["hip"],
            keypoints["shoulder"],
            keypoints["elbow"],
        ),

        "elbow": angle_3_points(
            keypoints["shoulder"],
            keypoints["elbow"],
            keypoints["wrist"],
        ),

        "wrist": compute_wrist_angle(keypoints),
    }

    posture_score = posture_weighted_score(angles)

    niosh = None

    if context.get("lifting_task") and context.get("calibrated"):

        niosh = niosh_rwl(
            H_cm=context["H_cm"],
            V_cm=context["V_cm"],
            D_cm=context["D_cm"],
            A_deg=angles["trunk"],
            FM=context["frequency_multiplier"],
            CM=context["coupling_multiplier"],
        )

    ccr = None

    if context.get("heart_rate"):

        ccr = cardiac_cost_relative(
            hr_work=context["hr_work"],
            hr_rest=context["hr_rest"],
            age=context["age"],
        )

    return {
        "angles": angles,

        "posture_score": posture_score,

        "risk_level": classify_risk(posture_score),

        "niosh": niosh,

        "ccr": ccr,

        "methodology": {
            "calibration_required": not context.get("calibrated", False),
            "camera_validation_required": True,
            "field_validation_required": True,
        },
    }

