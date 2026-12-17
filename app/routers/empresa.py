from fastapi import APIRouter

router = APIRouter(prefix="/empresa", tags=["Empresa"])


@router.get("/produtos")
def listar_produtos():
    # TODO: buscar os produtos no banco
    return []
