import cv2
from moviepy.editor import VideoFileClip, AudioFileClip

ruta_video = "videoEjemplo2.mp4"
ruta_audio = "Bad_Bonny_La_Vaca_Lola.mp3" 
ruta_video_texto = "vaca_texto_temporal.mp4"
ruta_final = "cover_vaca_lola_final.mp4"  

texto_lola = [
    "La vaca Lola, la vaca Lola",
    "tiene cabeza y tiene cola",
    "la vaca Lola, la vaca Lola",
    "tiene cabeza y tiene cola",
    "la vaca Lola, la vaca Lola",
    "tiene cabeza y tiene cola",
    "la vaca Lola, la vaca Lola",
    "tiene cabeza y tiene cola",
    "y hace muuu",
    "la vaca Lola, la vaca Lola",
    "tiene cabeza y tiene cola",
    "la vaca Lola, la vaca Lola",
    "tiene cabeza y tiene cola",
    "y hace muuu"
]

audio_clip = AudioFileClip(ruta_audio)
duracion_audio = audio_clip.duration#
print("Duración del audio de Bad Bonny:", duracion_audio, "segundos")

video = cv2.VideoCapture(ruta_video)
ret, frame = video.read()

if not ret:
    print("Error cargando el archivo: videoEjemplo2.mp4")
    exit()

alto, ancho, _ = frame.shape
print("Dimensiones detectadas del video:", alto, "x", ancho)
video.release()

video = cv2.VideoCapture(ruta_video)
codec = cv2.VideoWriter_fourcc(*'mp4v')
video_salida = cv2.VideoWriter(ruta_video_texto, codec, 30, (ancho, alto))

fps = 30
frame_count = 0
total_frases = len(texto_lola)

tiempo_por_frase = duracion_audio / total_frases
print("Tiempo asignado por frase:", tiempo_por_frase, "segundos")

while True:
    ret, frame = video.read()
    if not ret:
        break
        
    tiempo = frame_count / fps
    indice = int(tiempo / tiempo_por_frase)
    
    if indice >= total_frases:
        indice = total_frases - 1
        
    frase = texto_lola[indice]
    
    (w, h), _ = cv2.getTextSize(frase, cv2.FONT_HERSHEY_SIMPLEX, 1.2, 2)
    x = (ancho - w) // 2
    y = alto - 80
    
    cv2.rectangle(frame, (0, y - 40), (ancho, y + 20), (0, 0, 0), -1)
    
    cv2.putText(frame, frase, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 255), 2, cv2.LINE_AA)
    
    video_salida.write(frame)
    frame_count += 1

video.release()
video_salida.release()
print("Video temporal con subtítulos generado.")

print("Iniciando acople de audio con MoviePy...")
video_clip = VideoFileClip(ruta_video_texto)
audio_clip = AudioFileClip(ruta_audio)

duracion = min(video_clip.duration, audio_clip.duration)
video_clip = video_clip.subclip(0, duracion)
audio_clip = audio_clip.subclip(0, duracion)

video_final = video_clip.set_audio(audio_clip)
video_final.write_videofile(
    ruta_final,
    fps=30,
    codec="libx264",
    audio_codec="aac"
)

print("¡Proceso completado con éxito!")
print("Video final guardado como:", ruta_final)