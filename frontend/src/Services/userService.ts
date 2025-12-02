import { type User, type UserCreate } from "../Types/user";


export async function createUser(data: UserCreate): Promise<User> {
    const response = await fetch("http://127.0.0.1:8000/users", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    })
    return response.json();
}


export const CreateUser = async () => {
    const response = await fetch("http://127.0.0.1:8000/users", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        name: "Usuário Teste",
        email: "teste@email.com",
        password: "1234"
      })
    });
    console.log(await response.json());
}

export const getUsers = async () => {
    const response = await fetch("http://127.0.0.1:8000/users")
    console.log(await response.json());
    
}
