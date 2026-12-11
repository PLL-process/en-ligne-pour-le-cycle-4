# capture_fenetre.ps1 — capture la fenêtre de Cisco Packet Tracer elle-même (clé de voûte n°389).
#
# PrintWindow demande à la fenêtre de se dessiner dans une image : les fenêtres posées devant elle (un widget
# toujours au premier plan, une boîte masquée par la session de pilotage) n'apparaissent pas sur la capture, et
# l'image a la définition réelle de l'écran (SetProcessDPIAware), pas celle d'une capture réduite.
#
# Usage (PowerShell, sur le poste de Pascal) :
#   powershell -ExecutionPolicy Bypass -File capture_fenetre.ps1 -Sortie C:\...\capture.png [-Processus PacketTracer]
param(
  [Parameter(Mandatory = $true)][string]$Sortie,
  [string]$Processus = "PacketTracer"
)
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;
using System.Runtime.InteropServices;
public static class Fenetre {
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr hdc, uint flags);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left, Top, Right, Bottom; }
}
"@
[Fenetre]::SetProcessDPIAware() | Out-Null
$p = Get-Process -Name $Processus -ErrorAction Stop | Where-Object { $_.MainWindowHandle -ne 0 } | Select-Object -First 1
if (-not $p) { Write-Error "Aucune fenêtre $Processus ouverte"; exit 2 }
$h = $p.MainWindowHandle
$r = New-Object Fenetre+RECT
[Fenetre]::GetWindowRect($h, [ref]$r) | Out-Null
$l = $r.Right - $r.Left; $t = $r.Bottom - $r.Top
$bmp = New-Object System.Drawing.Bitmap $l, $t
$g = [System.Drawing.Graphics]::FromImage($bmp)
$hdc = $g.GetHdc()
[Fenetre]::PrintWindow($h, $hdc, 2) | Out-Null   # 2 = PW_RENDERFULLCONTENT
$g.ReleaseHdc($hdc); $g.Dispose()
$bmp.Save($Sortie, [System.Drawing.Imaging.ImageFormat]::Png); $bmp.Dispose()
Write-Output "$Sortie ${l}x${t}"
