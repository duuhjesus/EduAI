const API = "http://127.0.0.1:8000";

async function carregarProdutos(){

    try{

        const resposta = await fetch(API + "/produtos");

        const produtos = await resposta.json();

        document.getElementById("totalProdutos").textContent = produtos.length;

        const tabela = document.getElementById("listaProdutos");

        tabela.innerHTML = "";

        produtos.forEach(produto=>{

            tabela.innerHTML += `

            <tr>

                <td>${produto.id}</td>

                <td>${produto.nome}</td>

                <td>R$ ${produto.preco}</td>

                <td>${produto.estoque}</td>

                <td>${produto.categoria}</td>

                <td>

                    <button onclick="excluirProduto(${produto.id})">

                    🗑️ Excluir

                    </button>

                </td>

            </tr>

            `;

        });

    }

    catch(erro){

        console.error(erro);

    }

}

async function excluirProduto(id){

    if(!confirm("Deseja excluir este produto?")){

        return;

    }

    await fetch(API + "/produtos/" + id,{

        method:"DELETE"

    });

    carregarProdutos();

}

carregarProdutos();