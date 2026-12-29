
faturamento = 1200 #variavel tipo: int -> numero inteiro
custo = 700.55 #variavel tipo: float -> numero decimal
imposto = faturamento * 0.1
lucro = faturamento - custo - imposto
margem_lucro = lucro / faturamento

print ('O faturamento foi de ', faturamento)
print ('O custo foi de ', custo)
print ('O lucro foi de ', round(lucro, 1))
print ('A margem de lucro foi de', round(margem_lucro,1 ))
print ('O imposto foi de ', imposto)


# Mod -> % resto da divisão
tempo_de_contrato = 170
tempo_em_anos = 170/12
tempo_em_meses = 170%12
print ('Tempo em anos', tempo_em_anos)
print ('Tempo em anos', int(tempo_em_anos))
print ('tempo em meses', tempo_em_meses)