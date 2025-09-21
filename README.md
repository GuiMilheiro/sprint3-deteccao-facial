# Sprint 3: Detector Facial com OpenCV feito por:
- RM550295 - Guilherme Dejulio Milheiro
- RM550702 - Enzo Vasconcelos
- RM98323  - Felipe Hideki
- RM94188  - Jhonatan Curci
- RM94241  - Ricardo Queiroz

## Objetivo
Desenvolvimento de uma aplicação local em Python que utiliza a biblioteca OpenCV e o classificador Haar Cascade para realizar a detecção de rostos em tempo real via webcam. O projeto foca na demonstração prática de como os parâmetros do algoritmo afetam sua precisão e performance.

## Como Executar
1.  Garanta que o Python 3 e o pip estão instalados.
2.  Clone este repositório para sua máquina local.
3.  Abra um terminal na pasta do projeto e instale as dependências:
    ```bash
    pip install opencv-python numpy
    ```
4.  Execute o script principal:
    ```bash
    python seu_script.py
    ```
5.  A janela da webcam irá abrir, mostrando a detecção. Para fechar, selecione a janela e pressione a tecla 'q'.

## Dependências
-   `opencv-python`
-   `numpy` (se você usar o código de redimensionamento)

## Parâmetros Ajustáveis
A função `detectMultiScale` foi analisada com foco nos seguintes parâmetros:

* **`scaleFactor`**: Define o quanto a imagem é reduzida a cada passo da análise. Um valor próximo a 1.0 (ex: 1.05) é mais lento, porém mais detalhado. Foi observado que o valor precisa ser estritamente maior que 1 para evitar um erro na biblioteca.
* **`minNeighbors`**: Atua como um filtro de qualidade, definindo quantos retângulos vizinhos são necessários para que uma detecção seja considerada válida. Valores mais altos (ex: 5-8) aumentam a confiança no resultado e eliminam falsos positivos.

## Nota Ética sobre Uso de Dados Faciais
O desenvolvimento de tecnologias de detecção facial deve ser acompanhado de uma reflexão ética. É crucial considerar questões de privacidade, consentimento e o potencial de viés (bias) em algoritmos, que podem resultar em desempenhos desiguais para diferentes etnias e gêneros, reforçando a necessidade de transparência e responsabilidade.