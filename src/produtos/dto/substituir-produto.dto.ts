import { IsInt, IsNotEmpty, IsNumber, IsString, Min } from 'class-validator';

export class SubstituirProdutoDto {
  @IsString()
  @IsNotEmpty()
  nome!: string;

  @IsNumber({ maxDecimalPlaces: 2 })
  @Min(0.01)
  preco!: number;

  @IsInt()
  @Min(0)
  quantidade!: number;
}
