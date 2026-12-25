"""Convert a private legacy dummy_password CSV to password_hash values."""
from concurrent.futures import ProcessPoolExecutor
import os
from pathlib import Path
import tempfile

import pandas as pd
from werkzeug.security import generate_password_hash


def hash_password(password):
    return generate_password_hash(password, method="pbkdf2:sha256:100000")


def main():
    csv_path = Path(os.environ.get(
        "CREDIT_CREDENTIALS_CSV",
        Path(__file__).resolve().parent / "local_data" / "dummy_user_credentials.csv",
    )).expanduser().resolve()
    if not csv_path.is_file():
        raise SystemExit(f"Credentials CSV not found: {csv_path}")
    accounts = pd.read_csv(csv_path, dtype={"username": "string", "dummy_password": "string"})
    if "password_hash" in accounts.columns:
        print("Credentials already use password_hash; nothing changed.")
        return
    if not {"ID", "username", "dummy_password"}.issubset(accounts.columns):
        raise SystemExit("Expected legacy columns: ID, username, dummy_password.")
    if accounts[["username", "dummy_password"]].isna().any().any():
        raise SystemExit("CSV contains an empty username or password; fix it before migration.")

    passwords = accounts.pop("dummy_password").tolist()
    workers = min(8, os.cpu_count() or 1)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        accounts["password_hash"] = list(pool.map(hash_password, passwords))
    fd, temp_name = tempfile.mkstemp(prefix="credentials-", suffix=".csv", dir=csv_path.parent)
    os.close(fd)
    temp_path = Path(temp_name)
    try:
        accounts.to_csv(temp_path, index=False)
        os.replace(temp_path, csv_path)
    finally:
        temp_path.unlink(missing_ok=True)
    print(f"Converted {len(accounts)} credential rows to password_hash values.")


if __name__ == "__main__":
    main()
