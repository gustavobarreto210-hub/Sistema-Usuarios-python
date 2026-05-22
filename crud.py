from database import conexao, cursor


def cadastrar():

    while True:

        nome = input("Digite seu nome: ").strip()

        try:
            idade = int(input("Digite sua idade: "))

        except ValueError:
            print("Digite apenas números para idade!")
            continue

        if idade < 0:
            print("Idade inválida!")
            continue

        if nome == "":
            print("O nome não pode estar vazio!")
            continue

        cursor.execute(
            """
            INSERT INTO pessoas (nome, idade)
            VALUES (?, ?)
            """,
            (nome, idade)
        )

        conexao.commit()

        print("Cadastro realizado com sucesso!")

        continuar = input("Deseja cadastrar outra pessoa? (s/n): ")

        if continuar.lower() != "s":
            break


def listar():

    cursor.execute("SELECT * FROM pessoas")

    cadastros = cursor.fetchall()

    if not cadastros:
        print("Nenhum cadastro encontrado.")
        return

    print("Cadastros realizados:")

    for cadastro in cadastros:

        print(f"""
ID: {cadastro[0]}
Nome: {cadastro[1]}
Idade: {cadastro[2]}
""")


def buscar():

    try:
        id_usuario = int(input("Digite o ID da pessoa: "))

    except ValueError:
        print("Digite apenas números!")
        return

    cursor.execute(
        """
        SELECT * FROM pessoas
        WHERE id = ?
        """,
        (id_usuario,)
    )

    cadastro = cursor.fetchone()

    if cadastro:

        print(f"""
Pessoa encontrada:

ID: {cadastro[0]}
Nome: {cadastro[1]}
Idade: {cadastro[2]}
""")

    else:
        print("Pessoa não encontrada.")


def atualizar():

    try:
        id_usuario = int(input("Digite o ID da pessoa: "))

    except ValueError:
        print("Digite apenas números!")
        return

    novo_nome = input("Digite o novo nome: ").strip()

    try:
        nova_idade = int(input("Digite a nova idade: "))

    except ValueError:
        print("Digite apenas números para idade!")
        return

    if nova_idade < 0:
        print("Idade inválida!")
        return

    if novo_nome == "":
        print("O nome não pode estar vazio!")
        return

    cursor.execute(
        """
        UPDATE pessoas
        SET nome = ?, idade = ?
        WHERE id = ?
        """,
        (novo_nome, nova_idade, id_usuario)
    )

    conexao.commit()

    if cursor.rowcount > 0:
        print("Cadastro atualizado com sucesso!")

    else:
        print("Pessoa não encontrada.")


def deletar():

    try:
        id_usuario = int(input("Digite o ID da pessoa que deseja deletar: "))

    except ValueError:
        print("Digite apenas números!")
        return

    cursor.execute(
        """
        DELETE FROM pessoas
        WHERE id = ?
        """,
        (id_usuario,)
    )

    conexao.commit()

    if cursor.rowcount > 0:
        print("Cadastro deletado com sucesso!")

    else:
        print("Pessoa não encontrada.")