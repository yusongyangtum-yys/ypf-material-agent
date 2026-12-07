"""Mock SAP MM material master service.

A tiny stand-in for SAP's material master API, so the Agent has
something realistic to integrate with. Field names follow the SAP
standard table MARA and the API_PRODUCT_SRV OData service.
"""

from fastapi import FastAPI, HTTPException

app = FastAPI(title="Mock SAP MM - Material Master")

# Sample data kept in memory for now. A database comes in a later step.
# Product      = material number (MARA-MATNR)
# ProductType  = material type   (MARA-MTART), e.g. ERSA = spare parts
# BaseUnit     = base unit       (MARA-MEINS), e.g. EA = each
# ProductGroup = material group  (MARA-MATKL)
# Description  = short text      (MAKT-MAKTX)
#这里的三个例子仅作参考，其实没有任何意义；后续还是需要建一个数据库出来； 
MATERIALS = [
    {
        "Product": "100001",
        "ProductType": "ERSA",
        "BaseUnit": "EA",
        "ProductGroup": "VALVES",
        "Description": "Gate valve 2in 150# carbon steel flanged",
    },
    {
        "Product": "100002",
        "ProductType": "ERSA",
        "BaseUnit": "EA",
        "ProductGroup": "VALVES",
        "Description": "Ball valve 1in 300# stainless steel threaded",
    },
    {
        "Product": "100003",
        "ProductType": "ERSA",
        "BaseUnit": "EA",
        "ProductGroup": "FITTINGS",
        "Description": "Elbow 90deg 2in sch40 carbon steel butt weld",
    },
]


@app.get("/")
def health_check():
    """Confirm the service is running."""
    return {"service": "mock-sap-mm", "status": "ok"}


@app.get("/materials")
def list_materials():
    """Return all materials."""
    return MATERIALS


@app.get("/materials/{product}")
def get_material(product: str):
    """Return one material by its material number, or 404 if it doesn't exist."""
    for material in MATERIALS:
        if material["Product"] == product:
            return material
    raise HTTPException(status_code=404, detail=f"Material {product} not found")
