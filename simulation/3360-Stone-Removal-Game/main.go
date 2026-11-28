package main

func canAliceWin(n int) bool {
	res := false
	number := 10

	for n >= number {
		n -= number
		res = !res
		number -= 1
	}

	return res
}
