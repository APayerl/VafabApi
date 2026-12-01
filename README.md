# VafabApi
A small api wrapper to handle the complexity of getting the json and converting it to a typed object.

## Warning
Currently this uses a backward engineered API and could therefore break at any moment.

## Installation
```
pip install VafabApi
```

## Get started
How to use:

```Python
# At this point VafabMiljö does not have an official API.
from VafabApi import VafabUnafficial as Vafab

# Call with address
address = "..."
addr_id = Vafab.get_address_identifier(address).buildings[0]
print(addr_id)  # Prints the address id
addr_services = Vafab.get_service_info(addr_id)
print(addr_services)  # Prints the object containing all fetched services
```

### Download the schedule as PDF
```Python
pdf_bytes = Vafab.download_schedule(addr_id)
with open("hamtschema.pdf", "wb") as f:
    f.write(pdf_bytes)
```
Raises `VafabError` if the service does not return a PDF (for example for an invalid address).

### Dates
`RhService.startDate` / `stopDate` are returned as .NET dates (`/Date(...)/`). Use `start_datetime` / `stop_datetime`
for timezone-aware `datetime` objects (`None` when the service has no date). `nextWastePickup` is kept as a string,
since it is not always a date (for example `"v8 Feb 2027"`).

