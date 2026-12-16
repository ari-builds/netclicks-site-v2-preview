/* Sticky scroll sections and parallax - NetClicks */
(function(){
  'use strict';
  if(window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  // Permit Watch: sticky visual with step highlighting
  const permitWrap = document.querySelector('.permit-sticky-wrap');
  if(permitWrap){
    const steps = permitWrap.querySelectorAll('.plat-step');
    const stickVis = permitWrap.querySelector('.stick-visual .vis-panel .vis-content');
    const stepData = [
      {icon:'', title:'Permit Filed', desc:'Homeowner files a building permit with the city. We capture it instantly.', stat:'1,299 residential permits tracked'},
      {icon:'', title:'Address Blurred', desc:'Addresses are blurred in our feed until the client signs the agreement.', stat:'Privacy-first by design'},
      {icon:'', title:'Postcard Mailed', desc:'Personal postcard with QR code sent to the homeowner. Every scan is logged.', stat:'QR portal tracks every interaction'},
      {icon:'', title:'Lead Booked', desc:'Homeowner scans, books a consultation. Builder gets a qualified lead.', stat:'From permit to booked job'}
    ];

    function updatePermit(){
      const wrapRect = permitWrap.getBoundingClientRect();
      const mid = window.innerHeight * 0.55;
      steps.forEach((step, i) => {
        const stepRect = step.getBoundingClientRect();
        const isActive = stepRect.top < mid && stepRect.bottom > 0;
        step.classList.toggle('on', isActive);
        if(isActive && stepData[i] && stickVis){
          stickVis.innerHTML = `<div class="big">${stepData[i].icon}</div><h5 style="font-size:1.2rem;font-family:'Instrument Serif',serif;margin-bottom:12px">${stepData[i].title}</h5><p style="color:var(--mute);font-size:1.05rem;max-width:280px">${stepData[i].desc}</p><div style="color:var(--acc);font-weight:600;font-size:.85rem;margin-top:16px">${stepData[i].stat}</div>`;
        }
      });
    }

    window.addEventListener('scroll', updatePermit, {passive: true});
    updatePermit();
  }

  // How it works: sticky steps with screen content
  const howWrap = document.querySelector('.how-sticky-wrap');
  if(howWrap){
    const steps = howWrap.querySelectorAll('.how-step');
    const screens = howWrap.querySelectorAll('.how-screen');

    function updateHow(){
      const mid = window.innerHeight * 0.55;
      steps.forEach((step, i) => {
        const stepRect = step.getBoundingClientRect();
        const isActive = stepRect.top < mid && stepRect.bottom > 0;
        step.classList.toggle('on', isActive);
        if(screens[i]) screens[i].classList.toggle('on', isActive);
      });
    }

    window.addEventListener('scroll', updateHow, {passive: true});
    updateHow();
  }

  // Parallax on hero
  const hero = document.querySelector('.hero-parallax');
  if(hero){
    function parallaxHero(){
      const rect = hero.getBoundingClientRect();
      const progress = 1 - Math.max(0, Math.min(1, rect.top / window.innerHeight));
      hero.style.setProperty('--parallax-y', `${progress * 40}px`);
    }
    window.addEventListener('scroll', parallaxHero, {passive: true});
    parallaxHero();
  }

  // Proof section parallax
  const proofParallax = document.querySelector('.proof-parallax');
  if(proofParallax){
    function parallaxProof(){
      const rect = proofParallax.getBoundingClientRect();
      const progress = 1 - Math.max(0, Math.min(1, rect.top / window.innerHeight));
      proofParallax.style.setProperty('--parallax-y', `${progress * 40}px`);
    }
    window.addEventListener('scroll', parallaxProof, {passive: true});
  }
})();
