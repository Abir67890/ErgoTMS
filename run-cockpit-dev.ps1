Set-Location -LiteralPath "D:\ErgoAI_TMS\cockpit"

Write-Host "Dossier actuel :" -ForegroundColor Cyan
Get-Location

Write-Host ""
Write-Host "Lancement Next.js..." -ForegroundColor Green

npm run dev

Write-Host ""
Write-Host "PowerShell reste ouvert. Appuie sur Entrée pour fermer." -ForegroundColor Yellow
Read-Host