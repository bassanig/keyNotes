export interface UserBase {
    name: string;
    email: string;
    password: string;
}

export interface User extends UserBase {
    id: number;
}

export interface UserCreate extends UserBase {}