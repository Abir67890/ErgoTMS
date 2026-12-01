# ErgoAI_TMS Runbook

## 1. Local backend

```powershell
cd /d "C:\Users\Hp\OneDrive\Documents\Arduino\ErgoAI_TMS\server\app"
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

## 2. Local frontend

```powershell
cd /d "C:\Users\Hp\OneDrive\Documents\Arduino\ErgoAI_TMS\cockpit"
npm.cmd run dev
```

## 3. Desktop Tauri shell

```powershell
cd /d "C:\Users\Hp\OneDrive\Documents\Arduino\ErgoAI_TMS\cockpit"
npm.cmd run desktop:dev
```

## 4. Docker compose stack

```powershell
cd /d "C:\Users\Hp\OneDrive\Documents\Arduino\ErgoAI_TMS"
docker compose up --build
```

## 5. Quick health checks

```powershell
curl http://localhost:8000/health
curl http://localhost:8000/readiness
curl http://localhost:8000/metrics
```

## 6. Report studio

```text
http://localhost:3000/report-studio-ultra
http://localhost:3000/reports
```

## 7. Cockpit routes

```text
http://localhost:3000/cockpit
http://localhost:3000/upload
http://localhost:3000/statistics
http://localhost:3000/reliability
http://localhost:3000/history
http://localhost:3000/images
http://localhost:3000/backend
http://localhost:3000/prevention
```

## 8. Debug checklist

1. Verify `http://localhost:8000/health` returns `status=ok`.
2. Verify `http://localhost:8000/readiness` shows database and uploads directories.
3. If the frontend shows `insufficient evidence`, inspect the analysis payload for `video_analysis_available`, `analysis_mode`, `measurement_origin`, and `confidence_index`.
4. If Docker backend fails, confirm `server/Dockerfile` built and `requirements.txt` installed cleanly.
5. If Next.js crashes on memory, use the existing `NODE_OPTIONS=--max-old-space-size=4096` scripts.
