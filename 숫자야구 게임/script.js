const MAX_ATTEMPTS = 9
let answer = []
let attempts = MAX_ATTEMPTS

const inputs = document.querySelectorAll('.input-field')
const submitButton = document.querySelector('.submit-button')
const attemptsText = document.querySelector('#attempts')
const results = document.querySelector('#results')
const resultImg = document.querySelector('#game-result-img')

function createAnswer() {
    const numbers = []
    while (numbers.length < 3) {
        const number = Math.floor(Math.random() * 10)
        if (!numbers.includes(number)) {
            numbers.push(number)
        }
    }
    return numbers
}

function clearInputs() {
    inputs.forEach(function(input) {
        input.value = ''
    })
    inputs[0].focus()
}

function initGame() {
    answer = createAnswer()
    attempts = MAX_ATTEMPTS
    attemptsText.textContent = attempts
    results.innerHTML = ''
    results.style.width = '100%'
    resultImg.src = ''
    submitButton.disabled = false
    clearInputs()
}

function countResult(guess) {
    let strike = 0
    let ball = 0
    for (let i = 0; i < guess.length; i++) {
        if (guess[i] === answer[i]) {
            strike++
        } else if (answer.includes(guess[i])) {
            ball++
        }
    }
    return { strike, ball }
}

function showResult(guess, strike, ball) {
    let resultHTML = ''
    if (strike === 0 && ball === 0) {
        resultHTML = '<span class="out num-result">O</span>'
    } else {
        resultHTML = `${strike} <span class="strike num-result">S</span> ${ball} <span class="ball num-result">B</span>`
    }

    const row = document.createElement('div')
    row.className = 'check-result'
    row.innerHTML = `
        <div class="left">${guess.join(' ')}</div>
        <div>:</div>
        <div class="right">${resultHTML}</div>
    `
    results.appendChild(row)
}

function endGame(imageName) {
    resultImg.src = imageName
    submitButton.disabled = true
}

function check_numbers() {
    const values = Array.from(inputs).map(function(input) {
        return input.value
    })

    const isValid = values.every(function(value) {
        return /^[0-9]$/.test(value)
    })
    if (!isValid) {
        clearInputs()
        return
    }

    const guess = values.map(Number)
    const { strike, ball } = countResult(guess)

    attempts--
    attemptsText.textContent = attempts
    showResult(guess, strike, ball)
    clearInputs()

    if (strike === 3) {
        endGame('success.png')
    } else if (attempts === 0) {
        endGame('fail.png')
    }
}

initGame()
