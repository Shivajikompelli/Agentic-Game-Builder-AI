// === GAME VARIABLES ===
let canvas = document.getElementById('gameCanvas');
let ctx = canvas.getContext('2d');
let currentState = 'menu';
let score = 0;
let player = {
  x: canvas.width / 2,
  y: canvas.height - 50,
  width: 50,
  height: 50,
  speed: 5
};
let asteroids = [];
let enemyShips = [];
let bullets = [];

// === GAME STATE ===
function drawMenu() {
  ctx.fillStyle = '#000000';
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  ctx.font = '36px Arial';
  ctx.fillStyle = '#FFFFFF';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText('Asteroid Survivor', canvas.width / 2, canvas.height / 2 - 50);
  ctx.font = '24px Arial';
  ctx.fillText('Press Space to start', canvas.width / 2, canvas.height / 2);
}

function drawGameOver() {
  ctx.fillStyle = '#000000';
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  ctx.font = '36px Arial';
  ctx.fillStyle = '#FFFFFF';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText('Game Over', canvas.width / 2, canvas.height / 2 - 50);
  ctx.font = '24px Arial';
  ctx.fillText('Final Score: ' + score, canvas.width / 2, canvas.height / 2);
  ctx.fillText('Press R to restart', canvas.width / 2, canvas.height / 2 + 50);
}

function drawPlaying() {
  ctx.fillStyle = '#000000';
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  ctx.font = '24px Arial';
  ctx.fillStyle = '#FFFFFF';
  ctx.textAlign = 'left';
  ctx.textBaseline = 'top';
  ctx.fillText('Score: ' + score, 10, 10);
  ctx.fillStyle = '#00FF00';
  ctx.fillRect(player.x, player.y, player.width, player.height);
  for (let i = 0; i < asteroids.length; i++) {
    ctx.fillStyle = '#FF0000';
    ctx.fillRect(asteroids[i].x, asteroids[i].y, asteroids[i].width, asteroids[i].height);
  }
  for (let i = 0; i < enemyShips.length; i++) {
    ctx.fillStyle = '#0000FF';
    ctx.fillRect(enemyShips[i].x, enemyShips[i].y, enemyShips[i].width, enemyShips[i].height);
  }
  for (let i = 0; i < bullets.length; i++) {
    ctx.fillStyle = '#FFFFFF';
    ctx.fillRect(bullets[i].x, bullets[i].y, bullets[i].width, bullets[i].height);
  }
}

// === GAME LOGIC ===
function updatePlaying() {
  // Move player
  if (rightPressed) {
    player.x += player.speed;
  }
  if (leftPressed) {
    player.x -= player.speed;
  }
  if (player.x < 0) {
    player.x = 0;
  }
  if (player.x > canvas.width - player.width) {
    player.x = canvas.width - player.width;
  }

  // Move asteroids
  for (let i = 0; i < asteroids.length; i++) {
    asteroids[i].y += asteroids[i].speed;
    if (asteroids[i].y > canvas.height) {
      asteroids.splice(i, 1);
    }
  }

  // Move enemy ships
  for (let i = 0; i < enemyShips.length; i++) {
    enemyShips[i].y += enemyShips[i].speed;
    if (enemyShips[i].y > canvas.height) {
      enemyShips.splice(i, 1);
    }
  }

  // Move bullets
  for (let i = 0; i < bullets.length; i++) {
    bullets[i].y -= bullets[i].speed;
    if (bullets[i].y < 0) {
      bullets.splice(i, 1);
    }
  }

  // Collision detection
  for (let i = 0; i < asteroids.length; i++) {
    if (checkCollision(player, asteroids[i])) {
      currentState = 'game_over';
    }
  }
  for (let i = 0; i < enemyShips.length; i++) {
    if (checkCollision(player, enemyShips[i])) {
      currentState = 'game_over';
    }
    for (let j = 0; j < bullets.length; j++) {
      if (checkCollision(bullets[j], enemyShips[i])) {
        enemyShips.splice(i, 1);
        bullets.splice(j, 1);
        score += 10;
      }
    }
  }

  // Spawn asteroids and enemy ships
  if (Math.random() < 0.05) {
    asteroids.push({
      x: Math.random() * (canvas.width - 50),
      y: 0,
      width: 50,
      height: 50,
      speed: 2 + score / 100
    });
  }
  if (Math.random() < 0.01) {
    enemyShips.push({
      x: Math.random() * (canvas.width - 50),
      y: 0,
      width: 50,
      height: 50,
      speed: 1 + score / 100
    });
  }
}

// === EVENT HANDLERS ===
let rightPressed = false;
let leftPressed = false;
document.addEventListener('keydown', (e) => {
  if (e.key === 'ArrowRight') {
    rightPressed = true;
  }
  if (e.key === 'ArrowLeft') {
    leftPressed = true;
  }
  if (e.key === ' ') {
    if (currentState === 'menu') {
      currentState = 'playing';
    } else if (currentState === 'playing') {
      bullets.push({
        x: player.x + player.width / 2,
        y: player.y,
        width: 10,
        height: 10,
        speed: 5
      });
    }
  }
  if (e.key === 'r' && currentState === 'game_over') {
    currentState = 'menu';
    score = 0;
    player = {
      x: canvas.width / 2,
      y: canvas.height - 50,
      width: 50,
      height: 50,
      speed: 5
    };
    asteroids = [];
    enemyShips = [];
    bullets = [];
  }
});
document.addEventListener('keyup', (e) => {
  if (e.key === 'ArrowRight') {
    rightPressed = false;
  }
  if (e.key === 'ArrowLeft') {
    leftPressed = false;
  }
});

// === COLLISION DETECTION ===
function checkCollision(obj1, obj2) {
  if (obj1.x + obj1.width > obj2.x &&
    obj1.x < obj2.x + obj2.width &&
    obj1.y + obj1.height > obj2.y &&
    obj1.y < obj2.y + obj2.height) {
    return true;
  }
  return false;
}

// === GAME LOOP ===
function gameLoop() {
  if (currentState === 'menu') {
    drawMenu();
  } else if (currentState === 'playing') {
    drawPlaying();
    updatePlaying();
  } else if (currentState === 'game_over') {
    drawGameOver();
  }
  requestAnimationFrame(gameLoop);
}
gameLoop();