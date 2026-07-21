# Script de Configuração da Infraestrutura Local - D-Oryzon
# Execute este script no PowerShell do seu Windows Server/PC para aplicar as configurações

Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host "       D-Oryzon - Otimizacao, WebUI e Home Assistant     " -ForegroundColor Cyan
Write-Host "==========================================================" -ForegroundColor Cyan

# Garante que o arquivo docker-compose.yml está no mesmo diretório
if (-not (Test-Path "docker-compose.yml")) {
    Write-Host "[ERRO] O arquivo docker-compose.yml nao foi encontrado nesta pasta!" -ForegroundColor Red
    Write-Host "Certifique-se de que copiou ambos os arquivos para a mesma pasta no Windows." -ForegroundColor Yellow
    Pause
    Exit
}

# Derruba os containers antigos se existirem
Write-Host "`n[1/2] Parando e removendo containers antigos (Open WebUI / Home Assistant)..." -ForegroundColor Yellow
docker compose down

# Levanta os containers novos com a rede unificada
Write-Host "`n[2/3] Subindo containers otimizados (Open WebUI + Home Assistant)..." -ForegroundColor Green
docker compose up -d

# Inicia o AudioRelay em segundo plano (minimizado)
Write-Host "`n[3/3] Iniciando o sistema de audio (AudioRelay)..." -ForegroundColor Yellow
if (Test-Path "C:\Program Files (x86)\AudioRelay\AudioRelay.exe") {
    Start-Process -FilePath "C:\Program Files (x86)\AudioRelay\AudioRelay.exe" -WindowStyle Minimized
    Write-Host "AudioRelay iniciado com sucesso!" -ForegroundColor Green
} else {
    Write-Host "[AVISO] AudioRelay nao foi encontrado em C:\Program Files (x86)\AudioRelay\AudioRelay.exe" -ForegroundColor Red
}

Write-Host "`n==========================================================" -ForegroundColor Green
Write-Host " Sucesso! A infraestrutura foi configurada e esta ativa." -ForegroundColor Green
Write-Host " " -ForegroundColor Green
Write-Host " Acesse pelo seu Notebook ou Celular:" -ForegroundColor Cyan
Write-Host " -> Open WebUI (Modelos e Chats):  http://100.64.53.33:3000" -ForegroundColor Yellow
Write-Host " -> Home Assistant (Voz e IoT):     http://100.64.53.33:8123" -ForegroundColor Yellow
Write-Host "==========================================================" -ForegroundColor Green
Pause
