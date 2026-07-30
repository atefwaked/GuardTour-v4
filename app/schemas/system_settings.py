from pydantic import BaseModel


class SystemSettingsUpdate(BaseModel):
    company_name: str
    company_address: str
    company_phone: str
    company_email: str
    company_website: str

    language: str
    timezone: str
    date_format: str
    time_format: str

    map_provider: str
    default_latitude: str
    default_longitude: str
    default_zoom: str

    maintenance_mode: bool
