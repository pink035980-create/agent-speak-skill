import asyncio
import edge_tts
import sys
import subprocess
import os

async def synthesize(text, output_path):
    communicate = edge_tts.Communicate(text, "zh-TW-YunJheNeural")
    await communicate.save(output_path)

def play_audio(path):
    abs_path = os.path.abspath(path)
    ps_command = f"""
    Add-Type -AssemblyName PresentationCore
    $player = New-Object System.Windows.Media.MediaPlayer
    $player.Open('{abs_path}')
    Start-Sleep -Milliseconds 500
    $player.Play()
    $duration = $player.NaturalDuration
    $timeout = 0
    while (-not $duration.HasTimeSpan -and $timeout -lt 50) {{
        Start-Sleep -Milliseconds 100
        $duration = $player.NaturalDuration
        $timeout++
    }}
    if ($duration.HasTimeSpan) {{
        $seconds = $duration.TimeSpan.TotalSeconds
        Start-Sleep -Seconds ($seconds + 0.5)
    }} else {{
        Start-Sleep -Seconds 15
    }}
    $player.Close()
    """
    subprocess.run(["powershell", "-Command", ps_command], capture_output=True)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python speak_and_play.py <text>")
        sys.exit(1)
    text = sys.argv[1]
    output_file = os.path.join(os.path.dirname(__file__), "speech.mp3")
    asyncio.run(synthesize(text, output_file))
    play_audio(output_file)
