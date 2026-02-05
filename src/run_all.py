from src.bronze_ingest import main as bronze
from src.silver_conform import main as silver
from src.gold_build import main as gold

if __name__ == "__main__":
    bronze()
    silver()
    gold()
    print("Pipeline complete: bronze, silver, gold")