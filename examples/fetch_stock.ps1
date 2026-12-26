<#
.SYNOPSIS
  Zero-dependency PowerShell example for aikstockdata.com public JSON feeds.
  Compatible with Windows PowerShell 5.1+ and PowerShell 7+.

.DESCRIPTION
  Fetches index.json (coverage + freshness.status) and s/<ticker>.json, then prints
  ticker, name, last confirmed close, volume, and the feed freshness status.
  Missing values ($null) are shown as "n/a"; a real numeric 0 is printed as "0".

.EXAMPLE
  pwsh -File examples/fetch_stock.ps1 -Ticker "005930"

.EXAMPLE
  powershell -File examples/fetch_stock.ps1 -Ticker "000660"
#>
param(
    [string]$Ticker = "005930",
    [int]$TimeoutSec = 15
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

if ($Ticker -notmatch '^\d{6}$') {
    [Console]::Error.WriteLine("Invalid 6-digit KRX ticker: '$Ticker'. Expected format e.g. '005930'.")
    exit 2
}

if ($TimeoutSec -lt 1) { $TimeoutSec = 15 }

$BaseUrl = "https://aikstockdata.com/data/public"
$UserAgent = "aikstockdata-powershell-example/1.0 (+https://github.com/na77tech-creator/aikstockdata)"
$Headers = @{
    "Accept" = "application/json"
}

function Format-Value {
    param([object]$Value)
    # Preserve a real numeric 0; map only $null or an empty string to "n/a".
    if ($null -eq $Value -or ($Value -is [string] -and $Value -eq "")) {
        return "n/a"
    }
    return [string]$Value
}

function Get-Prop {
    param(
        [object]$Obj,
        [string]$Name
    )
    if ($null -eq $Obj) { return $null }
    $prop = $Obj.PSObject.Properties[$Name]
    if ($null -eq $prop) { return $null }
    return $prop.Value
}

function Get-Json {
    param([string]$Url)
    # Decode raw bytes as UTF-8 so Korean names stay intact on Windows PowerShell 5.1
    # even when a response omits "; charset=utf-8".
    $resp = Invoke-WebRequest -Uri $Url -Headers $Headers -UserAgent $UserAgent -TimeoutSec $TimeoutSec -UseBasicParsing
    $bytes = $resp.RawContentStream.ToArray()
    $text = [System.Text.Encoding]::UTF8.GetString($bytes)
    return ($text | ConvertFrom-Json)
}

function Get-DisplayName {
    param([object]$Obj)
    # Live s/<code>.json exposes name_ko / name_en (there is no top-level "name").
    foreach ($key in @("name", "name_ko", "name_en")) {
        $v = Get-Prop -Obj $Obj -Name $key
        if ($null -ne $v -and -not ($v -is [string] -and $v -eq "")) {
            return [string]$v
        }
    }
    return $null
}

try {
    $IndexData = Get-Json -Url "$BaseUrl/index.json"
} catch {
    [Console]::Error.WriteLine("Failed to fetch index.json: $($_.Exception.Message)")
    exit 1
}

$Coverage  = Get-Prop -Obj $IndexData -Name "coverage"
$Freshness = Get-Prop -Obj $IndexData -Name "freshness"

$Published   = Format-Value (Get-Prop -Obj $Coverage -Name "published_n")
$Universe    = Format-Value (Get-Prop -Obj $Coverage -Name "universe_n")
$FreshStatus = Format-Value (Get-Prop -Obj $Freshness -Name "status")
$QuoteAsOf   = Format-Value (Get-Prop -Obj $Freshness -Name "quote_as_of")

Write-Output ("coverage (published / universe): {0} / {1}" -f $Published, $Universe)
Write-Output ("freshness: {0} (quote_as_of {1})" -f $FreshStatus, $QuoteAsOf)

try {
    $StockData = Get-Json -Url "$BaseUrl/s/$Ticker.json"
} catch {
    [Console]::Error.WriteLine("Failed to fetch s/$Ticker.json: $($_.Exception.Message)")
    exit 1
}

$Quote = Get-Prop -Obj $StockData -Name "quote"
if ($null -eq $Quote) { $Quote = $StockData }

$ResolvedCode = Get-Prop -Obj $StockData -Name "code"
if ($null -eq $ResolvedCode -or ($ResolvedCode -is [string] -and $ResolvedCode -eq "")) { $ResolvedCode = $Ticker }

Write-Output ("ticker: {0}" -f (Format-Value $ResolvedCode))
Write-Output ("name:   {0}" -f (Format-Value (Get-DisplayName -Obj $StockData)))
Write-Output ("close:  {0}" -f (Format-Value (Get-Prop -Obj $Quote -Name "close")))
Write-Output ("volume: {0}" -f (Format-Value (Get-Prop -Obj $Quote -Name "volume")))
Write-Output "source: https://aikstockdata.com/ (non-commercial, attribution)"
