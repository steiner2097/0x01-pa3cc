import subprocess
import sys
import time
import psutil

cargas = [
    "carga_01000.txt",
    "carga_05000.txt",
    "carga_20000.txt",
    "carga_50000.txt",
]

versoes = [
    ("alternativa", "alternativa/pa3cc1.py"),
    ("final", "final/pa3cc2.py"),
]

with open("medicoes/medicoes.csv", "w", encoding="utf-8") as arquivo_csv:
    arquivo_csv.write("arquivo;versao;execucao;tempo_ms;memoria_mb\n")

    for carga in cargas:
        caminho_carga = "testes/" + carga

        for nome, script in versoes:
            for i in range(1, 4):
                proc = subprocess.Popen(
                    [sys.executable, script, caminho_carga],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.PIPE,
                    text=True
                )

                inicio = time.time()
                pico = 0.0
                estourou = False

                while proc.poll() is None:
                    if time.time() - inicio > 300:
                        proc.kill()
                        estourou = True
                        break

                    try:
                        mem = psutil.Process(proc.pid).memory_info().peak_wset / (1024 * 1024)
                        if mem > pico:
                            pico = mem
                    except psutil.Error:
                        pass

                    time.sleep(0.01)

                saida, erro = proc.communicate()

                if estourou:
                    linha = f"{carga};{nome};{i};NAO_TERMINOU;NAO_TERMINOU"
                else:
                    tempo = erro.split("TEMPO_MS")[1].split()[0]
                    linha = f"{carga};{nome};{i};{tempo};{pico:.2f}"

                print(linha)
                arquivo_csv.write(linha + "\n")
                arquivo_csv.flush()