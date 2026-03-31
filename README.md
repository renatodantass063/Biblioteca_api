Este projeto é uma API REST simples de uma biblioteca, desenvolvida com FastAPI em Python.
Ela permite gerenciar livros e leitores, simulando o funcionamento básico de um sistema de cadastro.

O objetivo principal é aprender arquitetura de software, separando bem as responsabilidades do código.

Conceito do Projeto:

A API segue uma arquitetura organizada em camadas:
	•	Routes (rotas) - recebem as requisições HTTP
	•	Services (serviços) - contêm a lógica do sistema
	•	Domain (domínio) - representam os objetos reais (Livro, Leitor)
	•	Repositories (repositório) - armazenam os dados (em memória)
	•	Schemas - definem entrada e saída da API

Endpoints:
Ex:
	•	GET/livros - lista livros
	•	POST/livros - cria livro
	•	GET/leitores - lista leitores


Como funciona:

Quando faz uma requisição:

Cliente (Postman / Browser)
        ->
Routes (recebe a requisição)
        ->
Services (processa a lógica)
        ->
Repository (salva/busca dados)
        ->
Retorna resposta
