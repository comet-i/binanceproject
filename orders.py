from binance.exceptions import BinanceAPIException, BinanceOrderException
from .validators import validate_order_params, validate_quantity

class OrderManager:
    def __init__(self, client, logger):
        self.client = client
        self.logger = logger

    def execute_futures_order(self, symbol, side, order_type, quantity, price=None):
        try:
            # Run validations
            validate_quantity(quantity)
            validate_order_params(order_type, price)

            params = {
                "symbol": symbol.upper(),
                "side": side.upper(),
                "type": order_type.upper(),
                "quantity": quantity
            }

            if order_type.upper() == "LIMIT":
                params["price"] = str(price)
                params["timeInForce"] = "GTC"

            self.logger.info(f"Placing Request: {params}")
            response = self.client.futures_create_order(**params)
            
            return {
                "success": True,
                "data": response
            }

        except (BinanceAPIException, BinanceOrderException) as e:
            self.logger.error(f"API Error: {e.message}")
            return {"success": False, "error": e.message}
        except Exception as e:
            self.logger.error(f"Logic Error: {str(e)}")
            return {"success": False, "error": str(e)}