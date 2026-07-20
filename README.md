# Projeto K8s - API FastAPI (ASA)

Este projeto é uma API RESTful desenvolvida em Python (FastAPI) e conteinerizada para rodar em um cluster Kubernetes (Kind), conectando-se a um banco de dados PostgreSQL externo, conforme visto em sala de aula.

## 🛠️ Pré-requisitos
Para executar este projeto localmente, é necessário ter instalado:
- **Docker**
- **Kubernetes** (Kind e Kubectl)
- **PostgreSQL** rodando localmente na porta `5432`

---

## ⚙️ 1. Configurando o Banco de Dados e IP

Antes de subir a infraestrutura, você precisa apontar as credenciais e o IP para o seu ambiente local:

**A) Configurar a senha do Banco de Dados:**
* Abra o arquivo `app/database.py`.
* Na variável `DATABASE_URL`, substitua `SUA_SENHA` pela senha do seu usuário `postgres` local.

**B) Configurar o IP da sua máquina:**
* Abra o arquivo `postgres-svc.yaml`.
* Na linha `ip: 192.168.0.236` (dentro de Endpoints), troque o IP pelo endereço IP da sua máquina na sua rede local.

---

## 🚀 2. Subindo o Ambiente Kubernetes

Abra o terminal na raiz deste repositório e siga os passos abaixo:

**Passo 1: Criar o cluster com a arquitetura da aula (1 Control Plane / 3 Workers)**
```
kind create cluster --name asa-cluster --config kind-config.yaml
```
**Passo 2: Construir a imagem Docker da API**
```
cd app
docker build -t sistema_python_asa:latest .
cd ..
```
**Passo 3: Carregar a imagem para dentro do cluster Kind**
```
kind load docker-image sistema_python_asa:latest --name asa-cluster
```
**Passo 4: Aplicar os manifestos no Kubernetes**
```
kubectl apply -f configmap.yaml
kubectl apply -f postgres-svc.yaml
kubectl apply -f deployment.yaml
kubectl apply -f hpa-projeto.yaml
```
## 🌐 3. Acessando a Aplicação
Para acessar a API de fora do cluster, faça o Port-Forward do serviço:
```
kubectl port-forward svc/projeto-asa-service 8000:8000
```
Mantenha o terminal aberto e acesse a documentação interativa (Swagger) pelo navegador:
👉 http://localhost:8000/docs

Projeto desenvolvido para a disciplina de ASA.
