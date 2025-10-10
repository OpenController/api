# OpenController API Setup Script for Windows
# Run as Administrator

Write-Host "🎮 OpenController API - Windows Setup" -ForegroundColor Cyan
Write-Host "======================================" -ForegroundColor Cyan
Write-Host ""

# ... (previous checks) ...

# Domain Configuration
Write-Host ""
Write-Host "═══════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "🌐 Domain Configuration" -ForegroundColor Cyan
Write-Host "═══════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "Enter your domain (without http/https):" -ForegroundColor White
Write-Host "Examples: " -ForegroundColor Gray
Write-Host "  • api.example.com" -ForegroundColor Gray
Write-Host "  • opencontroller.yourdomain.com" -ForegroundColor Gray
Write-Host "  • localhost (for local testing only)" -ForegroundColor Gray
Write-Host ""
$domain = Read-Host "Domain"

if ([string]::IsNullOrWhiteSpace($domain)) {
    Write-Host "⚠️  No domain provided. Using 'localhost' for development." -ForegroundColor Yellow
    $domain = "localhost"
}

# Generate secrets
Write-Host ""
Write-Host "🔐 Generating secrets..." -ForegroundColor Cyan

# Generate cryptographically secure 256-bit JWT secret
$jwtSecretBytes = New-Object byte[] 32
[Security.Cryptography.RNGCryptoServiceProvider]::Create().GetBytes($jwtSecretBytes)

# Helper function
Add-Type -TypeDefinition @"
public class HexConverter {
    public static string ToHex(byte[] bytes) {
        System.Text.StringBuilder hex = new System.Text.StringBuilder(bytes.Length * 2);
        foreach (byte b in bytes) {
            hex.AppendFormat("{0:x2}", b);
        }
        return hex.ToString();
    }
}
"@

$jwtSecret = [HexConverter]::ToHex($jwtSecretBytes)
Write-Host "✅ Generated 256-bit JWT secret" -ForegroundColor Green

# Generate database password
$dbPassword = -join ((65..90) + (97..122) + (48..57) | Get-Random -Count 24 | % {[char]$_})
Write-Host "✅ Generated database password" -ForegroundColor Green

# Construct API URL
$apiUrl = if ($domain -eq "localhost") { "http://localhost:8000" } else { "https://$domain" }
$corsOrigins = "$apiUrl,http://localhost:3000,http://localhost:8000"

# Create .env file (NO HARDCODED DOMAINS!)
Write-Host ""
Write-Host "📝 Creating .env file..." -ForegroundColor Yellow
@"
# ===========================================
# OpenController API Configuration
# ===========================================

# Domain Configuration
DOMAIN=$domain
API_URL=$apiUrl

# CORS Origins
CORS_ORIGINS=$corsOrigins

# ===========================================
# Database
# ===========================================
DATABASE_URL=postgresql://postgres:$dbPassword@localhost:5432/opencontroller

# ===========================================
# Redis
# ===========================================
REDIS_URL=redis://localhost:6379
CACHE_TTL=3600

# ===========================================
# Security
# ===========================================
SECRET_KEY=$jwtSecret
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# ===========================================
# GitHub OAuth
# ===========================================
GITHUB_CLIENT_ID=your_github_client_id_here
GITHUB_CLIENT_SECRET=your_github_client_secret_here
# GITHUB_REDIRECT_URI will be auto-generated as: $apiUrl/auth/github/callback

# ===========================================
# App Settings
# ===========================================
DEBUG=false
BEHIND_PROXY=true
TRUST_CLOUDFLARE=true

# ===========================================
# Rate Limiting
# ===========================================
RATE_LIMIT_PER_MINUTE=100
UPLOAD_RATE_LIMIT_PER_HOUR=10

# ===========================================
# Reputation System
# ===========================================
VOTE_UP_VALUE=1
VOTE_DOWN_VALUE=-1
AUTO_APPROVE_REPUTATION=100
VERIFIED_CONTRIBUTOR_REPUTATION=500
"@ | Out-File -FilePath .env -Encoding utf8

Write-Host "✅ .env file created" -ForegroundColor Green

# ... (database setup) ...

# GitHub OAuth setup instructions
Write-Host ""
Write-Host "═══════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "🔑 GitHub OAuth Setup Required" -ForegroundColor Cyan
Write-Host "═══════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Go to: " -NoNewline -ForegroundColor White
Write-Host "https://github.com/settings/developers" -ForegroundColor Blue
Write-Host "2. Click " -NoNewline -ForegroundColor White
Write-Host "'New OAuth App'" -ForegroundColor Yellow
Write-Host "3. Fill in:" -ForegroundColor White
Write-Host "   • Application name: " -NoNewline -ForegroundColor Gray
Write-Host "OpenController" -ForegroundColor White
Write-Host "   • Homepage URL: " -NoNewline -ForegroundColor Gray
Write-Host "$apiUrl" -ForegroundColor White
Write-Host "   • Callback URL: " -NoNewline -ForegroundColor Gray
Write-Host "$apiUrl/auth/github/callback" -ForegroundColor White
Write-Host "4. Copy the Client ID and Client Secret" -ForegroundColor White
Write-Host ""

# ... (rest of setup) ...

# Cloudflare Tunnel configuration
Write-Host ""
Write-Host "═══════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "☁️  Cloudflare Tunnel Configuration" -ForegroundColor Cyan
Write-Host "═══════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "Add this to your Cloudflare tunnel config.yml:" -ForegroundColor White
Write-Host ""
Write-Host "  - hostname: $domain" -ForegroundColor Yellow
Write-Host "    service: http://localhost:8000" -ForegroundColor Yellow
Write-Host ""
Write-Host "Then restart cloudflared service" -ForegroundColor Gray

# ... (rest of script) ...