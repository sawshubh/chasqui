import logging
from fastapi import APIRouter, Depends, HTTPException, status

router = APIRouter(prefix="/endpoints", tags=["Endpoints"])