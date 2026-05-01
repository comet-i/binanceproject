import argparse
import sys
from bot.logging_config import setup_logging
from bot.client import BinanceClient
from bot.orders import OrderManager
import inquirer

def interactive_mode():
    """Interactive mode using inquirer prompts"""
    questions = [
        inquirer.List('side',
                      message="What do you want to do?",
                      choices=['BUY', 'SELL']),
    ]
    answers = inquirer.prompt(questions)
    print(f"You chose: {answers['side']}")


def main():
    logger = setup_logging()
    
    parser = argparse.ArgumentParser(description="Binance Futures Testnet CLI Bot")
    parser.add_argument("--symbol", required=True, help="e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--qty", required=True, type=float)
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")

    args = parser.parse_args()

    try:
        client_wrapper = BinanceClient()
        manager = OrderManager(client_wrapper.get_futures_client(), logger)
        
        result = manager.execute_futures_order(
            args.symbol, args.side, args.type, args.qty, args.price
        )

        if result["success"]:
            data = result["data"]
            print("\nORDER SUCCESSFUL")
            print(f"Order ID:      {data.get('orderId')}")
            print(f"Status:        {data.get('status')}")
            print(f"Executed Qty:  {data.get('executedQty')}")
            print(f"Avg Price:     {data.get('avgPrice', 'N/A')}")
        else:
            print(f"\nORDER FAILED: {result['error']}")

    except Exception as e:
        logger.error(f"Critical Failure: {e}")
        print(f"Critical Error: {e}")

if __name__ == "__main__":
    main()