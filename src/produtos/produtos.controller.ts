import {
  Body,
  Controller,
  Delete,
  Get,
  HttpCode,
  HttpStatus,
  Param,
  ParseIntPipe,
  Patch,
  Post,
  Put,
} from '@nestjs/common';
import { AlterarProdutoDto } from './dto/alterar-produto.dto';
import { CriarProdutoDto } from './dto/criar-produto.dto';
import { SubstituirProdutoDto } from './dto/substituir-produto.dto';
import { Produto } from './produto.interface';
import { ProdutosService } from './produtos.service';

@Controller('produtos')
export class ProdutosController {
  constructor(private readonly produtosService: ProdutosService) {}

  @Post()
  @HttpCode(HttpStatus.CREATED)
  criar(@Body() dados: CriarProdutoDto): Produto {
    return this.produtosService.criar(dados);
  }

  @Get()
  listar(): Produto[] {
    return this.produtosService.listar();
  }

  @Get(':id')
  buscarPorId(@Param('id', ParseIntPipe) id: number): Produto {
    return this.produtosService.buscarPorId(id);
  }

  @Put(':id')
  substituir(
    @Param('id', ParseIntPipe) id: number,
    @Body() dados: SubstituirProdutoDto,
  ): Produto {
    return this.produtosService.substituir(id, dados);
  }

  @Patch(':id')
  alterar(
    @Param('id', ParseIntPipe) id: number,
    @Body() dados: AlterarProdutoDto,
  ): Produto {
    return this.produtosService.alterar(id, dados);
  }

  @Delete(':id')
  @HttpCode(HttpStatus.NO_CONTENT)
  remover(@Param('id', ParseIntPipe) id: number): void {
    this.produtosService.remover(id);
  }
}
