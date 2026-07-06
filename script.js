// Theme toggle with persistence
const themeToggle = document.getElementById('theme-toggle');
const body = document.body;
const mobileToggle = document.getElementById('mobile-toggle');
const mobileNav = document.getElementById('mobile-nav');
const navLinks = document.querySelectorAll('.nav-link');
const backToTop = document.getElementById('back-to-top');
const progressBar = document.getElementById('scroll-progress');
const scrollPrompt = document.querySelector('.scroll-down');
const typeTextElement = document.getElementById('typing-text');

const theme = localStorage.getItem('portfolio-theme') || 'dark';
body.dataset.theme = theme;
themeToggle.textContent = theme === 'dark' ? '☀️' : '🌙';

const texts = ['Full Stack Developer', 'React Developer', 'C++ Programmer'];
let currentTextIndex = 0;
let charIndex = 0;
let typingForward = true;

function updateTheme() {
  const current = body.dataset.theme === 'dark' ? 'light' : 'dark';
  body.dataset.theme = current;
  localStorage.setItem('portfolio-theme', current);
  themeToggle.textContent = current === 'dark' ? '☀️' : '🌙';
}

function toggleMobileNav() {
  mobileNav.classList.toggle('open');
}

function closeMobileNav() {
  mobileNav.classList.remove('open');
}

function animateTyping() {
  const currentText = texts[currentTextIndex];
  if (typingForward) {
    if (charIndex <= currentText.length) {
      typeTextElement.textContent = currentText.slice(0, charIndex);
      charIndex += 1;
      setTimeout(animateTyping, 100);
    } else {
      typingForward = false;
      setTimeout(animateTyping, 1500);
    }
  } else {
    if (charIndex >= 0) {
      typeTextElement.textContent = currentText.slice(0, charIndex);
      charIndex -= 1;
      setTimeout(animateTyping, 50);
    } else {
      typingForward = true;
      currentTextIndex = (currentTextIndex + 1) % texts.length;
      setTimeout(animateTyping, 300);
    }
  }
}

function updateScrollProgress() {
  const scrollTop = window.scrollY;
  const docHeight = document.documentElement.scrollHeight - window.innerHeight;
  const progress = docHeight > 0 ? (scrollTop / docHeight) * 100 : 0;
  progressBar.style.width = `${progress}%`;
}

function toggleBackToTop() {
  if (window.scrollY > 500) {
    backToTop.classList.add('show');
  } else {
    backToTop.classList.remove('show');
  }
}

function hideScrollPrompt() {
  if (window.scrollY > 50 && scrollPrompt) {
    scrollPrompt.classList.add('hidden');
  }
}

function setActiveLink() {
  const sections = document.querySelectorAll('section[id]');
  const scrollPos = window.scrollY + 120;

  sections.forEach((section) => {
    const top = section.offsetTop;
    const height = section.offsetHeight;
    const id = section.getAttribute('id');
    const link = document.querySelector(`a[href='#${id}']`);
    if (link) {
      if (scrollPos >= top && scrollPos < top + height) {
        link.classList.add('active');
      } else {
        link.classList.remove('active');
      }
    }
  });
}

themeToggle.addEventListener('click', updateTheme);
mobileToggle.addEventListener('click', toggleMobileNav);
mobileNav.addEventListener('click', (event) => {
  if (event.target.tagName === 'A') closeMobileNav();
});
navLinks.forEach((link) => {
  link.addEventListener('click', closeMobileNav);
});

window.addEventListener('scroll', () => {
  updateScrollProgress();
  toggleBackToTop();
  hideScrollPrompt();
  setActiveLink();
});

backToTop.addEventListener('click', () => {
  window.scrollTo({ top: 0, behavior: 'smooth' });
});

document.addEventListener('DOMContentLoaded', () => {
  animateTyping();
  updateScrollProgress();
  setActiveLink();
});
