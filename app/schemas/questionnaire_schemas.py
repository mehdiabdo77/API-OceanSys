from pydantic import BaseModel, Field
from typing import Optional, List

class QuestionnaireCreate(BaseModel):
    customer_code: int = Field(..., description="شناسه مشتری")
    store_type: Optional[str] = Field(None, description="نوع فروشگاه")
    ownership_type_id: Optional[int] = Field(None, description="شناسه وضعیت مالکیت")
    total_area: Optional[float] = Field(None, description="مساحت کل محل به مترمربع")
    branch_count: Optional[int] = Field(None, description="تعداد شعب کسب‌وکار")
    location_type_id: Optional[int] = Field(None, description="شناسه نوع محل فعالیت")
    customer_traffic_id: Optional[int] = Field(None, description="شناسه میزان مراجعه مشتریان")
    delivery_capability: Optional[bool] = Field(None, description="امکان ارسال کالا: بله/خیر")
    sales_potential_id: Optional[int] = Field(None, description="شناسه پتانسیل فروش")
    has_shelf: Optional[bool] = Field(None, description="آیا فروشگاه شلف دارد؟")
    has_refrigerator: Optional[bool] = Field(None, description="آیا فروشگاه یخچال دارد؟")
    inspector_notes: Optional[str] = Field(None, description="توضیحات تکمیلی بازرس")
