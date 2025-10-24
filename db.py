from sqlalchemy import create_engine, Column, String, Boolean, Integer
from sqlalchemy import select
# Importe a classe DeclarativeBase em vez da função
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Configuração da conexão com o banco de dados
db = "sqlite:///to_do_list.db"
engine = create_engine(db, echo=True)

# A classe base declarativa é criada diretamente
class Base(DeclarativeBase):
    pass

# A sessão é configurada com a classe Base
Session = sessionmaker(bind=engine)

# A classe Tarefa herda de Base e tem um __tablename__ definido
class Tarefa(Base):
    __tablename__ = "tarefas" # Adicione esta linha
    id = Column("id", Integer, autoincrement=True, primary_key=True)
    tarefa = Column("tarefa", String)
    feito = Column("feito", Boolean)

    def __init__(self, tarefa: str):
        self.tarefa = tarefa
        self.feito = False

    def to_dic(self):
        return {"id": self.id, "tarefa": self.tarefa, "feito": self.feito}

# Crie as tabelas no banco de dados com a nova classe Base
Base.metadata.create_all(bind=engine)

def add_tarefa(tarefa: str) -> dict: # Retorna um dicionário
    tarefa_obj = Tarefa(tarefa)
    with Session() as session:
        session.add(tarefa_obj)
        session.commit()
        # O commit pode invalidar o objeto, então recarregar ou retornar o dicionário após o commit é seguro
        return tarefa_obj.to_dic()

def delete_tarefa(tarefa: str | int):
    if tarefa is None:
        return
    
    with Session() as session:
        if isinstance(tarefa, str):
            tarefa_obj = session.scalars(select(Tarefa).where(Tarefa.tarefa == tarefa)).first()
        elif isinstance(tarefa, int):
            tarefa_obj = session.scalars(select(Tarefa).where(Tarefa.id == tarefa)).first()
        
        if tarefa_obj:
            session.delete(tarefa_obj)  # Passe o objeto para a função
            session.commit()
            return True  # Retorne um valor booleano ou o objeto antes de deletar
    return False
    
def get_tarefa() -> list[dict]: # O tipo de retorno é uma lista de dicionários
    with Session() as session:
        tarefas = session.scalars(select(Tarefa)).all()
        # Converte cada objeto Tarefa em um dicionário
        return [t.to_dic() for t in tarefas]
    
def update_tarefa(tarefa: str | int) -> dict | None: # Retorna um dicionário ou None
    if tarefa is None:
        return None
    
    with Session() as session:
        if isinstance(tarefa, str):
            tarefa_obj = session.scalars(select(Tarefa).where(Tarefa.tarefa == tarefa)).first()
        elif isinstance(tarefa, int):
            tarefa_obj = session.scalars(select(Tarefa).where(Tarefa.id == tarefa)).first()
        
        if tarefa_obj:
            tarefa_obj.feito = not tarefa_obj.feito
            session.commit()
            return tarefa_obj.to_dic()
    return None
    