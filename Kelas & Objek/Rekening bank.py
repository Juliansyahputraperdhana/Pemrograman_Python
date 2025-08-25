# Write code below 💖

class BankAccount:
  """
  Kelas yang merepresentasikan rekening bank sederhana.
  """
  
  def __init__(self, first_name, last_name, account_id, account_type, pin, balance):
    """
    Menginisialisasi rekening bank dengan detail nasabah dan saldo.
    """
    self.first_name = first_name
    self.last_name = last_name
    self.account_id = account_id
    self.account_type = account_type
    self.pin = pin
    self.balance = balance

  def deposit(self, amount):
    """
    Menambahkan dana ke rekening dan mengembalikan saldo baru.
    """
    if amount > 0:
      self.balance += amount
      print(f"Setoran berhasil. Saldo baru Anda adalah: ${self.balance:.2f}")
    else:
      print("Setoran harus lebih dari $0.")
    return self.balance

  def withdraw(self, amount):
    """
    Mengambil dana dari rekening dan mengembalikan jumlah yang ditarik.
    """
    if amount > 0 and self.balance >= amount:
      self.balance -= amount
      print(f"Penarikan berhasil. Saldo baru Anda adalah: ${self.balance:.2f}")
      return amount
    elif amount > self.balance:
      print("Saldo tidak cukup untuk penarikan ini.")
      return 0
    else:
      print("Penarikan harus lebih dari $0.")
      return 0

  def display_balance(self):
    """
    Mencetak saldo rekening saat ini.
    """
    print(f"Saldo saat ini untuk rekening {self.account_id} adalah: ${self.balance:.2f}")


# Inisialisasi objek BankAccount baru
my_account = BankAccount(
    first_name="Jane",
    last_name="Doe",
    account_id=12345,
    account_type="Savings",
    pin=9876,
    balance=500.00
)

print("--- Demonstrasi transaksi bank ---")

# Setorkan $96 ke dalam akun
my_account.deposit(96)

# Tarik $25 dari akun
my_account.withdraw(25)

# Cetak saldo akun saat ini
my_account.display_balance()