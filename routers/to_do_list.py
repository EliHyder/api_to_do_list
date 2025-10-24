from fastapi import APIRouter
from db import get_tarefa, add_tarefa, delete_tarefa, update_tarefa
from pydantic import BaseModel

router = APIRouter(prefix="/to_do_list", tags=["list"])

class tarefa(BaseModel):
    tarefa: str | int

@router.get("/")
def pegar_tarefa():
    return get_tarefa()

@router.post("/")
def adicionar_tarefa(tarefa: tarefa):
    return add_tarefa(tarefa.tarefa)

@router.delete("/")
def deletar_tarefa(tarefa: tarefa):
    return delete_tarefa(tarefa.tarefa)

@router.patch("/")
def atulizar_tarefa(tarefa: tarefa):
    return update_tarefa(tarefa.tarefa)