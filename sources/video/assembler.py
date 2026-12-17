# Pose la musique sur la vidéo muette, ramenée à -14 LUFS (loudnorm de ffmpeg, deux passes), en AAC 192 kb/s.
# python3 assembler.py <video-muette.mp4> <musique.wav> <sortie.mp4>
import json, subprocess, sys
video, wav, sortie = sys.argv[1:4]
cible = 'I=-14:TP=-1.5:LRA=11'
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', wav, '-af', f'loudnorm={cible}:print_format=json', '-f', 'null', '-'],
                   capture_output=True, text=True, check=True).stderr
m = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
af = (f"loudnorm={cible}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
      f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', video, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                '-af', af, '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', sortie], check=True)
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', sortie, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
print('intégré', [l.strip() for l in r.splitlines() if l.strip().startswith('I:')][-1])
