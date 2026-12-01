"""Amostra o uso de CPU e RAM visível ao sistema operacional."""

import argparse
import csv
import math
from contextlib import nullcontext
from datetime import datetime
from pathlib import Path

import psutil


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--intervalo", type=float, default=1.0, help="Segundos por amostra")
    parser.add_argument("--amostras", type=int, default=0, help="0 para rodar até Ctrl+C")
    parser.add_argument("--limite-cpu", type=float, default=85.0)
    parser.add_argument("--limite-ram", type=float, default=85.0)
    parser.add_argument("--csv", type=Path, help="Caminho para um novo arquivo CSV")
    args = parser.parse_args()

    if not math.isfinite(args.intervalo) or args.intervalo <= 0:
        parser.error("--intervalo deve ser um número finito maior que zero")
    if args.amostras < 0:
        parser.error("--amostras deve ser zero ou maior")
    if not all(0 <= limite <= 100 for limite in (args.limite_cpu, args.limite_ram)):
        parser.error("os limites devem estar entre 0 e 100")

    try:
        destino = args.csv.open("x", newline="", encoding="utf-8") if args.csv else nullcontext()
        with destino as arquivo:
            escritor = csv.writer(arquivo, delimiter=";") if arquivo else None
            if escritor:
                escritor.writerow(["data_hora", "cpu_pct", "ram_pct", "ram_disponivel_gib", "alerta"])

            contagem = 0
            while args.amostras == 0 or contagem < args.amostras:
                cpu = psutil.cpu_percent(interval=args.intervalo)
                ram = psutil.virtual_memory()
                disponivel_gib = ram.available / (1024 ** 3)
                horario = datetime.now().astimezone().isoformat(timespec="seconds")
                acima = []
                if cpu >= args.limite_cpu:
                    acima.append("CPU")
                if ram.percent >= args.limite_ram:
                    acima.append("RAM")
                alerta = "ALERTA " + " e ".join(acima) if acima else "OK"

                print(
                    f"{horario} | CPU {cpu:5.1f}% | RAM {ram.percent:5.1f}% "
                    f"({disponivel_gib:.2f} GiB disponíveis) | {alerta}",
                    flush=True,
                )
                if escritor:
                    escritor.writerow([horario, cpu, ram.percent, round(disponivel_gib, 2), alerta])
                    arquivo.flush()
                contagem += 1
    except KeyboardInterrupt:
        print("\nMonitor encerrado.")
    except (OSError, psutil.Error) as erro:
        parser.exit(1, f"Falha no monitor: {erro}\n")


if __name__ == "__main__":
    main()
