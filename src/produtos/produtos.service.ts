import { Injectable, NotFoundException } from '@nestjs/common';
import { AlterarProdutoDto } from './dto/alterar-produto.dto';
import { CriarProdutoDto } from './dto/criar-produto.dto';
import { SubstituirProdutoDto } from './dto/substituir-produto.dto';
import { Produto } from './produto.interface';

@Injectable()
export class ProdutosService {
  private readonly produtos: Produto[] = [];
  private proximoId = 1;

  criar(dados: CriarProdutoDto): Produto {
    const produto: Produto = {
      id: this.proximoId++,
      ...dados,
    };

    this.produtos.push(produto);
    return produto;
  }

  listar(): Produto[] {
    return this.produtos;
  }

  buscarPorId(id: number): Produto {
    const produto = this.produtos.find((item) => item.id === id);

    if (!produto) {
      throw new NotFoundException(`Produto com ID ${id} não encontrado.`);
    }

    return produto;
  }

  substituir(id: number, dados: SubstituirProdutoDto): Produto {
    const indice = this.buscarIndice(id);
    const produto: Produto = { id, ...dados };
    this.produtos[indice] = produto;
    return produto;
  }

  alterar(id: number, dados: AlterarProdutoDto): Produto {
    const produto = this.buscarPorId(id);

    if (dados.nome !== undefined) produto.nome = dados.nome;
    if (dados.preco !== undefined) produto.preco = dados.preco;
    if (dados.quantidade !== undefined) produto.quantidade = dados.quantidade;

    return produto;
  }

  remover(id: number): void {
    const indice = this.buscarIndice(id);
    this.produtos.splice(indice, 1);
  }

  private buscarIndice(id: number): number {
    const indice = this.produtos.findIndex((item) => item.id === id);

    if (indice === -1) {
      throw new NotFoundException(`Produto com ID ${id} não encontrado.`);
    }

    return indice;
  }
}
