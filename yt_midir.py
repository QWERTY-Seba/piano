from yt_dlp import YoutubeDL



ydl_opts = {
    'format': 'bv*[height<=720][fps=60]/bv*[height<=720]',  # Usa 720p como máximo y 30fps si está disponible
    'postprocessors': [],  # No extraer audio
    'outtmpl': './descargas/%(title)s.%(ext)s',  # Nombre basado en el título del video
    'merge_output_format': 'mp4',  # Formato de salida si hay que hacer merge (aunque sin audio no se mergea)
    'noplaylist': True,  # Evita descargar listas completas si el link es de un video en una playlist
    'overwrites' : True
}


#GUARDAR LOS VIDEOS DESCARGADOS EN ALGUNA PARTE ESPECIFICA PARA LUEGO MOSTRARLOS EN LA GUI


def descargar_video(url):
    #USAR CALIDAD ESPECIFICA Y SIN AUDIO, TALVEZ CON FPS ESPECIFICO
    with YoutubeDL(ydl_opts) as ydl:
        codigo_respuesta = ydl.download(url)
        info = ydl.extract_info(url, download=False)
        nombre_archivo = ydl.prepare_filename(info)

        if codigo_respuesta != 0:
            return [False, f"Error al intentar descargar el video codigo:{codigo_respuesta}"]
        
        return [True, nombre_archivo]

print(descargar_video("https://youtu.be/GfnIHIhCJ4g"))