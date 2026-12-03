
from tele import TeleP
from datetime import date
from datetime import datetime
from pathlib import Path
import json
import logging
import requests
import argparse

def reminder(event_type, event_date, log, baseUrlEvents):
    print(event_date)

    if baseUrlEvents is None or (
        isinstance(baseUrlEvents, str) and not baseUrlEvents.strip()
    ):
        raise ValueError("baseUrlEvents cannot be null or empty")

    base_url = baseUrlEvents.rstrip("/")
    url = base_url + "/" + event_type + "/" + event_date
    print(url)
    print(event_type)
    data = requests.get(url).json()

    if not data:
        msg = "Nessun evento per oggi " + event_date
        TeleP(msg)
        return

    event_date_obj = date.fromisoformat(event_date)

    # Iterate through the JSON array
    for item in data:
        msg = ""
                
        if(event_type == "today"):
            if(item["eventType"] <= 2):
                msg =  "Evento di oggi: " + item["description"] 
            else:    
                msg =  "Evento di oggi: " + item["dateEvent"] + ", " + item["description"] 
        else:
            msg =  "Evento del " + item["dateEvent"] + ", " +  item["description"] 
            
        TeleP(msg)
        log.info(msg)

    log.info("*** Events reminder, END ***")

if __name__ == "__main__":

    config_path = Path(__file__).resolve().parent / "appsettings.json"
    with config_path.open("r", encoding="utf-8") as config_file:
        config = json.load(config_file)

    baseUrl=config["BaseUrlEvents"]
    
    parser = argparse.ArgumentParser(description="Reminder eventi")
    parser.add_argument("-type", "--type", dest="event_type", default="today",
                        help="Tipo di ricerca (es: today)")
    parser.add_argument("-data", "--data", dest="event_date", default=str(date.today()),
                        help="Data in formato YYYY-MM-DD (es: 2025-11-20)")
    args = parser.parse_args()
    oggi = datetime.now().strftime("%Y-%m-%d")
    if args.event_type == "data":
        oggi = args.event_date
    logging.basicConfig(filename="log/events_reminder_" + oggi +  ".log",
                    format='%(asctime)s %(message)s',
                    filemode='w')
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)
    logger.info("*** Events reminder, START ***")
    
    reminder(event_type=args.event_type, event_date=args.event_date, log= logger, baseUrlEvents=baseUrl)