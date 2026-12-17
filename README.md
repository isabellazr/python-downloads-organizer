# Organizador de Downloads

Automação em Python 3.10+ para organizar uma pasta por extensão. A primeira execução mostra o que mudaria. Só a opção `--aplicar` move arquivos.

## Experimente com uma pasta de teste

Crie uma pasta chamada `amostra` e coloque cópias de dois arquivos nela. No terminal, a partir da raiz do projeto, execute

```bash
python automacaoDownload.py amostra
python automacaoDownload.py amostra --aplicar
```

Um arquivo `foto.JPG` vai para `amostra/Imagens/`. Extensões desconhecidas vão para `Outros/`. Arquivos parciais (.part, .tmp, .crdownload), links simbólicos e subpastas são ignorados. Se o destino já existe, o original permanece no lugar. Erros ou conflitos retornam código 1. Use uma pasta pessoal sem alterações simultâneas. Não há função de desfazer.

## Como funciona

- [categorias.py](categorias.py) define o mapa de extensões.
- [organizador.py](organizador.py) calcula cada destino e informa o resultado com `yield`.
- [automacaoDownload.py](automacaoDownload.py) lê os argumentos e exibe os resultados.

## Testes

Execute `python -m pip install pytest` e `python -m pytest -q`. A fixture `tmp_path` cria uma pasta isolada por teste. Para estudar o caso de conflito, observe como o teste verifica o conteúdo das duas cópias após a tentativa de mover.

## Autora

Feito por **Isabella Rodrigues**.

- GitHub: [github.com/isabellazr](https://github.com/isabellazr)
- LinkedIn: [linkedin.com/in/isabellazrodrigues](https://www.linkedin.com/in/isabellazrodrigues/)
