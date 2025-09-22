import cv2 
import numpy as np
import json
import os.path




#DETECTAR SI HAY TECLADO
#---DETECTAR SI EL TECLADO MANTIENE POSICION EN CASO DE DETECTAR OTRA COSA
#---DETECTAR SU ALTURA
#DETECTAR PIANO
#VALIDAR DIMENSIONES SIMETRICAS
#DETECTAR EL NUMERO DE TECLAS

#HACER QUE EL USUARIO CONFIRME QUE LO QUE SE DETECTO SEA CIERTO

#BUSCAR LOS COLORES QUE SE ESTEN USANDO
#ASIGNAR MANO A CADA NOTA
#BUSCAR PRIMERA PULSACION DE TECLA
#DETECTAR VELOCIDAD DE MOVIMIENTO DE NOTAS
#MAPEAR PULSACIONES
#GENERAR MIDI


sharp = ["A#1","C#1","D#1","F#1","G#1","A#2","C#2","D#2","F#2","G#2","A#3","C#3","D#3","F#3","G#3","A#4","C#4","D#4","F#4","G#4","A#5","C#5","D#5","F#5","G#5","A#6","C#6","D#6","F#6","G#6","A#7","C#7","D#7","F#7","G#7","A#8"] 
no_sharp = ["A1","B1","C1","D1","E1","F1","G1","A2","B2","C2","D2","E2","F2","G2","A3","B3","C3","D3","E3","F3","G3","A4","B4","C4","D4","E4","F4","G4","A5","B5","C5","D5","E5","F5","G5","A6","B6","C6","D6","E6","F6","G6","A7","B7","C7","D7","E7","F7","G7","A8","B8","C8"]
k = ["A", "B","C","D","E","F","G"]
PROPORCION_NEGRAS_BLANCAS = 0.6923
MAXIMA_DESVIACION = 0.1
MAXIMA_CANTIDAD_TECLAS_PRESIONADAS = 10 #PASADO ESTE VALOR SE IGNORARA TODAS LAS TECLAS PRESIONADAS

#SI EL TECLADO NO ESTA COMPLETO ENTONCES EL USUARIO DEBERA SEÑALAR C4
def solicitar_confirmacion_usuario():
    pass

def mostrar_altura_teclado(frame, altura_teclado):
    
    frame[altura_teclado][:] = [0,0,255]

    cv2.imshow(".", frame)
    cv2.waitKey(0)

def mostrar_teclas_detectadas( frame, altura_teclado, posicion_teclas):
    for color, nota_pos in posicion_teclas.items():
        if color == "otro":
            continue

        for pos_1, pos_2 in nota_pos:
            
            tono = [0,255,0] if color == "blanco" else [0,0,255]
            

            punto_medio = int((pos_1+pos_2)/2)
            frame[altura_teclado-10:altura_teclado+10, punto_medio] = tono

    cv2.imshow(".", frame)
    cv2.waitKey(0)
    
#ESTO VA CAMBIANDO DEPENDIENDO DEL VIDEO, ASEGURAR QUE NO SEA BLANCO O NEGRO
def extraer_color_pixel(pixel):

#     # SOLUCION GPT CONSIDERAR
# return "negro" if np.mean(pixel) > 127 else "blanco"
# # En vez de:
# return "negro" if np.mean(pixel) < 127 else "blanco"
    if pixel[0] >= 180 and pixel[1] >= 180 and pixel[2] >= 180:
        return "blanco"
                                  
    if pixel[0] <= 120 and pixel[1] <= 120 and pixel[2] <= 120:
        return "negro"

    return  "otro"

#AGREGAR ITERACION DE X POSICIONES DONDE PODRIA ESTAR
#OPTIMIZAR LA MANERA EN LA QUE SE DETECTA EN CASO DE SER NECESARIO
def extraer_posiciones_teclas(frame, altura_teclado):
    #SI FALLA N VECES SALTAR EL FRAME
    #NO ES EFICIENTE PERO SIRVE
    #PRIMERO VALIDAR SI HAY PATRON DE RAYAS, LUEGO MAPPEAR LAS TECLAS
    #DETECTAR SI ES QUE NO SE ENCUENTRA EL COLOR NEGRO O BLANCO
    
    #VALIDAR QUE HAYAN AL MENOS 10pixel para arriba y 10 abajo
    inicio_tecla = 0
    color_anterior = None

    teclas = {}
    

    for idx, pixel in enumerate(frame[altura_teclado]):
        color_pixel = extraer_color_pixel(pixel)

        if color_anterior is None: #CAMBIAR A pixel[0] talvez
            color_anterior = color_pixel


        if color_pixel != color_anterior or idx+1 == frame.shape[1] :
            if teclas.get(color_anterior) is None:
                teclas[color_anterior] = []

            #EVITAR QUE SE GUARDEN DOS NEGROS SEGUIDOS
            if idx - inicio_tecla > 2 :
                teclas[color_anterior].append((inicio_tecla, idx))

            inicio_tecla = idx
        
        color_anterior = color_pixel

    return teclas

def detectar_teclas_presionadas(frame, altura_teclado, posiciones_teclas):
    res = {}
    for tipo, notas in posiciones_teclas.items():
        for nota, posicion_tecla in notas:
            pixel = frame[altura_teclado][posicion_tecla]
            color_pixel = extraer_color_pixel(pixel)
            if color_pixel != tipo:
                res[nota] = pixel
    return res

def extraer_colores_mano_usada():
    pass

def transformar_video_a_json(nombre_archivo):

    #CAMBIAR A ALGO MAS DINAMICO
    POSIBLE_POSICION_TECLADO = 0.17#0.12 #% RESPECTO A LA ALTURA DEL FRAME

    debug = False #MOSTRAR O DESCTACAR LA POSICION DETECTADA DEL PIANO EN EL FRAME
    if not os.path.isfile(nombre_archivo):
        raise FileNotFoundError 

    cap = cv2.VideoCapture(nombre_archivo)

    frame_count = 0
    posicion_teclas = {}
    res = {"notes" : []}
    altura_teclado = None
    fps = cap.get(cv2.CAP_PROP_FPS)
    altura_frame = cap.get(4)
    altura_teclado = int(altura_frame - altura_frame * POSIBLE_POSICION_TECLADO)
    primera_pulsacion = False
    teclas_activas = {}


    while cap.isOpened():
        ret, frame = cap.read()
        
        if ret:
            tiempo_actual_frame = round(frame_count / fps,3)

            #MOVER ESTO A OTRA PARTE, SOLO HACER LA PRIMERA VEZ
            if not posicion_teclas:
                posicion_teclas = extraer_posiciones_teclas(frame, altura_teclado)
                blancas = posicion_teclas.get("blanco")
                negras = posicion_teclas.get("negro")
                
                #VALIDAR QUE LA PROPORCION SEA IDENTICA 
                #QUE ESTEN AMBAS TECLAS 

                if blancas is None or negras is None or len(blancas) < 10 or len(negras) < 10:
                    #mostrar_altura_teclado(frame, altura_teclado )
                    minutos = int(tiempo_actual_frame // 60)
                    segundos = int(tiempo_actual_frame % 60)
                    print(f"No se detecto piano en {minutos:02d}:{segundos:02d}")
                    frame_count += fps // 2 #CAMBIAR DEPENDIENDO DEL FRAME RATE
                    posicion_teclas = None
                    cap.set(cv2.CAP_PROP_POS_FRAMES, frame_count)
                    continue


                #TRANSFORMAR A NOTAS PRIMERO
                cantidad_blancas = len(posicion_teclas["blanco"])
                cantidad_negras = len(posicion_teclas["negro"])
                proporcion_teclas = cantidad_negras / cantidad_blancas
                print(cantidad_blancas, cantidad_negras)
                
                #CREAR MODO ON GO, NO  SE PUEDE SALTAR EN LA CANCION PERO SE PUEDE TOCAR MIENTRAS SE PARSEA
                if proporcion_teclas <  PROPORCION_NEGRAS_BLANCAS -  MAXIMA_DESVIACION or proporcion_teclas >  PROPORCION_NEGRAS_BLANCAS +  MAXIMA_DESVIACION:
                    print("proporciones irrealistas de piano")
                    mostrar_teclas_detectadas(frame, altura_teclado, posicion_teclas)
                    raise Exception("muchas teclas")
                
                if cantidad_blancas != 52 or cantidad_negras != 36:
                    #mostrar_teclas_detectadas(frame, altura_teclado, posicion_teclas)
                    print("PIANO INCOMPLETO")
                    #raise Exception("PIANO INCOMPLETO")
                posicion_teclas.pop("otro")
                
                for pos in range(cantidad_blancas):
                    dis = posicion_teclas["blanco"][pos]
                    posicion_teclas["blanco"][pos] = [no_sharp[pos] , (dis[0] + dis[1])//2  ] 
                
                for pos in range(cantidad_negras):
                    dis = posicion_teclas["negro"][pos]
                    posicion_teclas["negro"][pos] = [sharp[pos] , (dis[0] + dis[1])//2] 


                
            presionadas = detectar_teclas_presionadas(frame, altura_teclado=altura_teclado, posiciones_teclas=posicion_teclas)
            
            if len(presionadas) > MAXIMA_CANTIDAD_TECLAS_PRESIONADAS:
                minutos = int(tiempo_actual_frame // 60)
                segundos = int(tiempo_actual_frame % 60)
                print(f"MAS DE {MAXIMA_CANTIDAD_TECLAS_PRESIONADAS} PRESIONADAS", f"{minutos:02d}:{segundos:02d}")
                continue
            
            if not primera_pulsacion:
                if  len(presionadas) > 0:
                    primera_pulsacion = True
                    frame_count = 0 
                    tiempo_actual_frame = 0  

            
            

            #REVISAR LAS TECLAS ACTIVAS CONTRA LAS PRESIONADAS, SI LA ACTIVA NO ESTA, MANDARLA AL JSON AL TIEMPO ACTUAL Y SACARLA DE  ACTIVAS
            #SI LA PRESIONADA ESTA EN ACTIVA, NO HACER NADA
            #SI LA PRESIONADA NO ESTA EN ACTIVA, GUARDAR JUNTO A INICIO
            #AL DETECTAR LA PRIMERA PULSACION, CAMBIAR EL TIEMPO DEL FRAME A 0
            
            #SE IRA A LAGGEAR ESTO EN FPS ALTOS?
            a_borrar = []
            for tecla, (tiempo_comienzo, pixel) in teclas_activas.items():
                if tecla not in presionadas:                   
                    res["notes"].append({"name" : tecla, "start" : tiempo_comienzo, "end" : tiempo_actual_frame, "color" : pixel.tolist()})
                    a_borrar.append(tecla)


            for tecla, pixel in presionadas.items():
                if teclas_activas.get(tecla) is None:
                    teclas_activas[tecla] = (tiempo_actual_frame, pixel)
                    continue

            for tecla in a_borrar:
                teclas_activas.pop(tecla)

            frame_count += 1
        else:
            cap.release()
            break
    
    #CAMBIAR A DINAMICO
    with open(f"sebaba.json", "w") as outfile:
        outfile.write(json.dumps(res))

    print("ok")

transformar_video_a_json("descargas/Chopin - Nocturne Op. 9 No. 2 - EASY Piano tutorial.webm")