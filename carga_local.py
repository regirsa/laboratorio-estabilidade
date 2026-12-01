"""Compara 1 e 8 workers processando a mesma fila simulada de ordens."""

from concurrent.futures import ThreadPoolExecutor
from math import ceil
from time import perf_counter, sleep

TOTAL_ORDENS = 120


def processar_ordem(enviada_em):
    # Simula o tempo de espera de uma consulta de ordem ao banco.
    sleep(0.05)
    return (perf_counter() - enviada_em) * 1000


def medir(workers):
    inicio = perf_counter()
    with ThreadPoolExecutor(max_workers=workers) as executor:
        tarefas = [
            executor.submit(processar_ordem, perf_counter())
            for _ in range(TOTAL_ORDENS)
        ]
        latencias_ms = sorted(tarefa.result() for tarefa in tarefas)

    duracao = perf_counter() - inicio
    p95_ms = latencias_ms[ceil(0.95 * len(latencias_ms)) - 1]
    print(
        f"{workers} worker(s) | {TOTAL_ORDENS} ordens | {duracao:.2f} s | "
        f"{TOTAL_ORDENS / duracao:.1f} ordens/s | p95 {p95_ms:.0f} ms",
        flush=True,
    )


if __name__ == "__main__":
    medir(1)
    medir(8)
