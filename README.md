Versão do Python: 3.14.8 no Windows 11

Comando das medições: uv run --with psutil python medicoes/medir.py (precisa do psutil) (aviso: realmente demora muito) (ele gera medicoes/medicoes.csv com as 3 execuções de cada carga, a tabela das medições usa a mediana das 3 execuções)

Ele mediu o pico de memória (peak_wset) com o psutil (está fora do código) durante ou o término do código ou quando estoura o tempo limite (na final e na alternativa)

O código não foi reaproveitado dos projetos anteriores. Houve uso de IA para identificação de erros e aprendizado.
