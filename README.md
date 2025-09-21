# Sprint 3: Detector Facial com OpenCV feito por:
- RM550295 - Guilherme Dejulio Milheiro
- RM550702 - Enzo Vasconcelos
- RM98323  - Felipe Hideki
- RM94188  - Jhonatan Curci
- RM94241  - Ricardo Queiroz

## Objetivo
O objetivo deste projeto foi desenvolver uma aplicação local em Python que utiliza a biblioteca OpenCV e o classificador Haar Cascade para detectar rostos em tempo real através de uma webcam. O foco principal foi a análise e demonstração de como os parâmetros do algoritmo impactam a performance da detecção.

## Como Executar
1.  Certifique-se de ter o Python 3 instalado.
2.  Clone este repositório ou baixe os arquivos para uma pasta.
3.  Instale a dependência necessária:
    ```bash
    pip install opencv-python
    ```
4.  Execute o script principal a partir do seu terminal:
    ```bash
    python Sprint3.py
    ```
5.  A janela da webcam irá abrir. Para fechar, selecione a janela e pressione a tecla 'q'.

## Dependências
-   `opencv-python`

## Parâmetros Analisados (`detectMultiScale`)
Durante o desenvolvimento, os seguintes parâmetros foram analisados para otimizar a detecção:

* **`scaleFactor`**: Controla o fator de redução da imagem a cada passo da detecção. Valores pequenos como `1.05` são mais lentos, porém mais detalhados e precisos. Foi observado que este valor precisa ser obrigatoriamente maior que 1 para o funcionamento correto da biblioteca.
* **`minNeighbors`**: Define o critério de "qualidade" da detecção. Um valor mais alto (ex: `8`) resulta em menos falsos positivos, tornando a detecção mais robusta e estável.
* **`minSize`**: Define o tamanho mínimo do objeto a ser detectado (em pixels). É útil para ignorar objetos muito pequenos que poderiam ser falsos positivos e para otimizar a performance, focando apenas em rostos de tamanho relevante.

## Nota Ética sobre o Uso de Dados Faciais
O uso de tecnologias de reconhecimento e detecção facial deve ser feito de forma responsável e ética. É fundamental garantir a privacidade e o consentimento dos indivíduos, além de estar ciente dos possíveis vieses (bias) que algoritmos pré-treinados podem conter, o que pode levar a performances desiguais para diferentes grupos demográficos.