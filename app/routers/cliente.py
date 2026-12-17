from fastapi import APIRouter

router = APIRouter(prefix="/cliente", tags=["Cliente"])


@router.get("/cardapio")
def ver_cardapio():
    # TODO: buscar o cardápio no banco
    return []
