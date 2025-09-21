# Script untuk menambahkan Ollama ke PATH environment variable

# Path ke direktori Ollama
$ollamaPath = "C:\Users\ASUS\AppData\Local\Programs\Ollama"

# Periksa apakah path sudah ada di PATH
$currentPath = [Environment]::GetEnvironmentVariable("Path", "User")
if ($currentPath -notlike "*$ollamaPath*") {
    # Tambahkan Ollama ke PATH
    $newPath = $currentPath + ";" + $ollamaPath
    [Environment]::SetEnvironmentVariable("Path", $newPath, "User")
    Write-Host "Ollama telah ditambahkan ke PATH environment variable." -ForegroundColor Green
    Write-Host "Silakan restart terminal atau komputer Anda untuk menerapkan perubahan." -ForegroundColor Yellow
} else {
    Write-Host "Ollama sudah ada di PATH environment variable." -ForegroundColor Cyan
}

# Tampilkan versi Ollama
Write-Host "\nMencoba menjalankan 'ollama -v'..." -ForegroundColor Cyan
try {
    & "$ollamaPath\ollama.exe" -v
} catch {
    Write-Host "Gagal menjalankan 'ollama -v'. Error: $_" -ForegroundColor Red
}

Write-Host "\nPetunjuk penggunaan Ollama:" -ForegroundColor Cyan
Write-Host "1. Untuk melihat versi: ollama -v" -ForegroundColor White
Write-Host "2. Untuk melihat bantuan: ollama" -ForegroundColor White
Write-Host "3. Untuk melihat daftar model: ollama list" -ForegroundColor White
Write-Host "4. Untuk menjalankan model: ollama run <nama_model>" -ForegroundColor White