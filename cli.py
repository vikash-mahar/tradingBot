import argparse
import logging

from bot.client import get_client
from bot.orders import place_order
from bot.validators import *
from bot.logging_config import setup_logging

def main():
    setup_logging()

    parser = argparse.ArgumentParser()
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        validate_side(args.side)
        validate_order_type(args.type)
        validate_price(args.type, args.price)

        client = get_client()

        print("Placing order...")
        logging.info(f"Request: {vars(args)}")

        order = place_order(
            client,
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("✅ Order placed successfully!")
        print(order)

        logging.info(f"Response: {order}")

    except Exception as e:
        print("❌ Error:", e)
        logging.error(str(e))


if __name__ == "__main__":
    main()