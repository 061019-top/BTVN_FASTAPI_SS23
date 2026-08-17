from typing import List

from fastapi import APIRouter, Depends, HTTPException, status

from app.database import resources
from app.dependencies.auth import get_current_user, require_admin
from app.schemas.resource import ResourceCreate, ResourcePublish, ResourceResponse

router = APIRouter(prefix="/resources", tags=["Resources"])


@router.get("", response_model=List[ResourceResponse])
def list_resources(current_user: dict = Depends(get_current_user)):
    if current_user["role"] == "admin":
        return resources
    return [resource for resource in resources if resource["is_published"]]


@router.get("/{resource_id}", response_model=ResourceResponse)
def get_resource_detail(resource_id: int, current_user: dict = Depends(get_current_user)):
    resource = next((item for item in resources if item["id"] == resource_id), None)

    if resource is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tài nguyên không tồn tại")

    if current_user["role"] != "admin" and not resource["is_published"]:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tài nguyên không tồn tại")

    return resource


@router.post("", response_model=ResourceResponse, status_code=status.HTTP_201_CREATED)
def create_resource(body: ResourceCreate, admin_user: dict = Depends(require_admin)):
    new_id = max((item["id"] for item in resources), default=0) + 1
    new_resource = {
        "id": new_id,
        "title": body.title,
        "description": body.description,
        "url": body.url,
        "is_published": body.is_published,
        "created_by": admin_user["username"],
    }
    resources.append(new_resource)
    return new_resource


@router.patch("/{resource_id}/publish", response_model=ResourceResponse)
def publish_resource(
    resource_id: int,
    body: ResourcePublish,
    admin_user: dict = Depends(require_admin),
):
    resource = next((item for item in resources if item["id"] == resource_id), None)
    if resource is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tài nguyên không tồn tại")

    resource["is_published"] = body.is_published
    return resource


@router.delete("/{resource_id}")
def delete_resource(resource_id: int, admin_user: dict = Depends(require_admin)):
    resource = next((item for item in resources if item["id"] == resource_id), None)
    if resource is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tài nguyên không tồn tại")

    resources[:] = [item for item in resources if item["id"] != resource_id]
    return {"message": f"Đã xóa tài nguyên id {resource_id} thành công"}
