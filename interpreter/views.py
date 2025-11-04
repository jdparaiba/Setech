# Setech/interpreter/views.py

from django.shortcuts import render
from django.http import HttpResponse


# A view agora se chama interpretar_pdf
def interpretar_pdf(request):
    context = {}

    if request.method == 'POST':
        # Obtém o arquivo enviado através do atributo name="pdf_file" do HTML
        uploaded_file = request.FILES.get('pdf_file')

        if uploaded_file:
            # Simulação da extração (Lógica real virá na Parte 3)
            file_name = uploaded_file.name

            simulated_result = (
                f"Arquivo Recebido: {file_name}\n"
                f"Tamanho: {round(uploaded_file.size / 1024, 2)} KB\n"
                "Status: Pronto para processamento inteligente."
            )

            # O resultado será passado para o template via contexto
            context['result'] = simulated_result

        else:
            context['result'] = "Erro: Nenhum arquivo foi enviado."

    # Renderiza o template. O nome do arquivo dentro da subpasta 'interpreter/'
    return render(request, 'interpreter/extrair_dados.html', context)


from django.shortcuts import render

# Create your views here.
