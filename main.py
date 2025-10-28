import yt_dlp as yt
import tkinter as tk
from tkinter import messagebox

FONT = ("Segoe UI",11)


#PARTE DO DOWNLOAD --> PEGA O LINK DO INPUT DO TK E A OPÇÃO SELECIONADA E APÓS ISSO EXECUTA O COMANDO

def baixar_mp3():
    link = entrada.get().strip()
    # if not link:
    #     messagebox.showerror(title="erro",message="Digite um texto valido por favor")
    
    
    ydl_opts={
        'format': 'bestaudio/best',
        'outtmpl': '%(title)s.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }
    
    try:
        with yt.YoutubeDL(ydl_opts) as ydl:
            ydl.download([link])
        messagebox.showinfo(title="sucesso",message="Download MP3 feito com sucesso")
    except Exception as e:
        messagebox.showerror(title="erro",message="Erro: " + str(e))


def baixar_mp4():
    link = entrada.get().strip()
    
    
    ydl_opts = {
        "format": "bestvideo+bestaudio/best",
        "merge_output_format": "mp4",  # força juntar vídeo+áudio num arquivo mp4
        "outtmpl": "%(title)s.%(ext)s"  # nome do arquivo
    }
    
    try:
        with yt.YoutubeDL(ydl_opts) as ydl:
            ydl.download([link])
        messagebox.showinfo(title="sucesso",message="Download MP4 feito com sucesso")
    except Exception as e:
        messagebox.showerror(title="erro",message="Erro: "+str(e))
    



#PARTE DA JANELA --> TK SIMPLES COM BOTOES E OPÇÕES DE AUDIO E BEST QUALITY

main = tk.Tk()
main.title("Youtube Donwloader")
main.geometry("400x200")
main.config(bg="#363636")



label = tk.Label(main, text="Digite o link do video:", fg="#000000", font=("Segoe UI",14,"bold"), bg="#363636")
label.pack(pady=10)


entrada = tk.Entry(main, bg="#adadad",fg="#000000",font=FONT)
entrada.pack(pady=10)

botaoMP3 = tk.Button(main, text="MP3", bg="#8d8d8d",fg="#000000",font=FONT, command=baixar_mp3)
botaoMP3.pack(pady=10)

botaoMP4 = tk.Button(main, text="MP4", bg="#8d8d8d",fg="#000000",font=FONT, command=baixar_mp4)
botaoMP4.pack(pady=10)



main.mainloop()