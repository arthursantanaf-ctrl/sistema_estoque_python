carrinho = {"arroz": 25, "feijao": 12.4, "leite": 4.90, "carne": 40.,}

def adicionar():
  produto = input("digite o produto a adicionar: ")
  preco = float(input("digite o preço do produto: "))

  if produto in carrinho: 
    carrinho[produto] += + preco
    print(f"produto {produto} ja consta no sitema, preço atualizado para R${preco} ")

  else:
    carrinho[produto] = carrinho[produto] = preco
    print(f"produto {produto} cadastrado com sucesso, preço inserido foi R${preco}")

def remover():
  remover = input("digite o material a remover: ")
  if remover in carrinho:
    carrinho.pop(remover)
    print("material removido com sucesso! ")
  else:
    print("esse material não consta no carrinho! ")

def total():
  total = 0
  for i in carrinho.values():
    total = total + i
  print(carrinho)
  print( f"R$ {total}")



while True:
  try:
    menu = input("digite adicionar, remover, valor ou sair: ")
    if menu == "adicionar":
     adicionar()
    elif menu == "remover":
      remover()
    elif menu == "valor":
      total()
    elif menu == "sair":
      quit()
  except ValueError:
    print("opçao digitada errada")
      