# Sunrise hosipital appointment reminder
patient = input("patient name: ").strip().title()

doctor = "Dr.Rao"

hour = 10

fee = 500.00

is_first_visit = True

print(f"Hello {patient}, your appointent with {doctor} is at {hour}:00 AM.")

print(f"Consultation fee: Rs. {fee:.2f}")


if is_first_visit:
	print("Please bring a Photo ID and past reports.")
