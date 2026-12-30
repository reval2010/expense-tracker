import requests
import json
from datetime import datetime as date
import re


def api(path):
    return "http://127.0.0.1:8000" + path


def income_notes():
    while True:
        try:
            income = int(input("Income Nominal : "))
            frm = input("Income From : ")
        except ValueError:
            print("income angka bukan huruf")
        else:
            if frm.isdigit():
                print("Masukan from income huruf bukan angka")
            elif frm == "":
                print("Harap jangan kosongkan input")
            elif not re.fullmatch(r"[A-Za-z ]+", frm):
                print("Input tidak boleh mengandung simbol aneh")
            else:
                time = date.now()
                time_str = str(time)
                data = {
                    "income": income,
                    "froom": frm,
                    "time": time_str
                }
                try:
                    res = requests.post(api("/api/v1/income"), json=data, timeout=10)
                except Exception as e:
                    print(e)
                else:
                    print(res.status_code)
                    print(json.dumps(res.json(), indent=4))


def expenditure_notes():
    while True:
        try:
            nominal = int(input("Nominal : "))
            to = input("What For : ")
        except ValueError:
            print("Masukan angka")
        else:
            if to.isdigit():
                print("Masukan huruf bukan angka")
            elif not re.fullmatch(r"[A-Za-z ]+", to):
                print("Input tidak boleh mengandung simbol aneh")
            elif to == "":
                print("harap masukan input to")
            else:
                time = date.now()
                time_str = str(time)
                data = {
                    "nominal": nominal,
                    "to": to,
                    "time": time_str
                }
                try:
                    res = requests.post(api("/api/v1/expenditure"), json=data, timeout=10)
                except Exception as e:
                    print(e)
                else:
                    print(res.status_code)
                    print(json.dumps(res.json(), indent=4))

def average_income():
    try:
        res = requests.get(api("/api/v1/avg-income"))
    except Exception as e:
        print(e)
    else:
        print(res.status_code)
        print(json.dumps(res.json(), indent=4))

def average_expenditure():
    try:
        res = requests.get(api("/api/v1/avg-expenditure"))
    except Exception as e:
        print(e)
    else:
        print(res.status_code)
        print(json.dumps(res.json(), indent=4))
average_expenditure()











































def main():
    while True:
        print("1. Catatan Pemasukan")
        print("2. Catatan Pengeluaran")
        print("3. Rata Rata Pemasukan")
        print("4. Rata Rata Pengeluaran")
        try:
            inp = int(input("Input : "))
        except ValueError:
            print("Masukan angka bukan yang lain")
        else:
            if inp < 1 or inp > 4:
                print("Masukan angka yang benar sesuai list")
            elif inp == 1:
                pass
            elif inp == 2:
                pass
            elif inp == 3:
                pass
            elif inp == 4:
                pass