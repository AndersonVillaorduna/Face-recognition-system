from src.api.face_recognition_routes import face_recognition_router

logger = logging.getLogger("APIRoutes")

router = APIRouter()


router.include_router(face_recognition_router, prefix="/rc", tags=["rc"])