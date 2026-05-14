aluno1 = {
    "nome": 'allyfh',
    "idade": 20,
    'nota': 10
}

aluno2 = {
    "nome": 'douglas',
    "idade": 22,
    'nota': 4
}

aluno3 = {
    "nome": 'kevem',
    "idade": 19,
    'nota': 2
}

alunos = [aluno1, aluno2, aluno3]

for aluno in alunos:
    if aluno["nota"] >= 7:
        print(f'Nome: {aluno["nome"]} | Nota: {aluno["nota"]} | Aprovado')
    else:
        print(f'Nome: {aluno["nome"]} | Nota: {aluno["nota"]} | Reprovado')

total_alunos_aprovados = sum(1 for aluno in alunos if aluno["nota"] >= 7)

print(f'Total de alunos aprovados: {total_alunos_aprovados}')

media_notas = sum(aluno["nota"] for aluno in alunos) / len(alunos) if alunos else 0
print(f'Média das turma {media_notas:.2f}')