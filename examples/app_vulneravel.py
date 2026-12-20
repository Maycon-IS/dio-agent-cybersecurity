import sqlite3


def main():
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY,
            usuario TEXT,
            senha TEXT
        )
    """)

    cursor.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
        ("usuario_teste", "senha_ficticia")
    )

    usuario = input("Usuario: ")
    senha = input("Senha: ")

    # Exemplo intencionalmente inseguro.
    consulta = (
        "SELECT * FROM usuarios WHERE usuario = '"
        + usuario
        + "' AND senha = '"
        + senha
        + "'"
    )

    try:
        resultado = cursor.execute(consulta).fetchone()

        if resultado:
            print("Login realizado.")
        else:
            print("Credenciais invalidas.")

    except sqlite3.Error:
        print("Erro na consulta SQL.")

    finally:
        conexao.close()


if __name__ == "__main__":
    main()