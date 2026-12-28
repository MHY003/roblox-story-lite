# Narrator with Qwen3-TTS on the CPU (about 5-10 min). Needs: uv pip install qwen-tts soundfile
# and the model Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign (huggingface.co) in ./m. Run: python erzaehler_qwen.py 2
# Even seeds use the English voice description (about 130 Hz, matches the earlier narrator). Add "x" for a short test.
import sys,torch,time,soundfile as sf
from qwen_tts import Qwen3TTSModel
seed=int(sys.argv[1]);torch.set_num_threads(2);torch.manual_seed(seed)
T="""Die richtige Nummer ist: die Vier!
Er hat keinen Schatten.
Und seine Jacke hing nie an der Wand.
Ich zeigte auf ihn.
Nur ich konnte ihn sehen.
Nach der Schule folgte ich ihm in den Keller.
Dort hing ein uraltes Klassenfoto.
Und er war darauf.
Vor dreißig Jahren hat man ihn beim Ausflug vergessen.
Niemand hat nachgezählt.
Ich gab ihm die Hand und zählte: Fünf. Sechs.
Da lächelte er.
Am nächsten Morgen zählte die Lehrerin durch.
Aber auf meinem Platz saß er.
Dann sah ich auf den Boden.
Ich hatte keinen Schatten mehr.
Bitte, schreib die Zahl Sechs in die Kommentare!
Damit mich jemand mitzählt."""
I=["Male voice, 25 years old, native German speaker, standard German without accent. Medium-low pitch around 130 Hz, warm natural chest voice, slightly husky, conversational. He tells a true scary story close to the microphone: tense, nervous, breathy, with real fear and suspenseful pauses; near the end sad and pleading. Never announcer-like, never robotic.","Erwachsener Mann, Mitte zwanzig, tiefe, warme, leicht raue männliche Stimme, deutscher Muttersprachler ohne Akzent. Erzählt natürlich und nah am Mikrofon eine wahre Gruselgeschichte: angespannt, nervös, mit echter Angst und Spannungspausen, am Ende traurig und flehend."][seed%2]
if len(sys.argv)>2: T="\n".join(T.split("\n")[:3])
t=time.time();m=Qwen3TTSModel.from_pretrained('m',device_map='cpu',dtype=torch.bfloat16,attn_implementation='sdpa');print('load',time.time()-t,flush=True)
w,sr=m.generate_voice_design(text=T,language='German',instruct=I,max_new_tokens=1100);sf.write(f'{"test" if len(sys.argv)>2 else "take"}{seed}.wav',w[0],sr);print('done',seed,len(w[0])/sr,'s audio in',time.time()-t,flush=True)
