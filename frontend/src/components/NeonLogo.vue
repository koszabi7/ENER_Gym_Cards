<template>
  <div class="mb-12 pt-32 flex flex-col items-center">
    <div class="flex items-center gap-2 scale-125 mb-8">
      <span class="text-4xl font-thin uppercase tracking-widest text-white">e</span>
      <svg width="40" height="80" viewBox="0 0 80 140" class="neon-bolt overflow-visible">
        <path d="M25 130 L35 25 L45 105 L55 10" stroke="#ccff00" stroke-width="12" fill="none" stroke-linecap="butt" stroke-linejoin="miter" stroke-miterlimit="10" />
        <path d="M25 130 L35 25 L45 105 L55 10" stroke="white" stroke-width="3" fill="none" stroke-linecap="butt" stroke-linejoin="miter" opacity="0.6" />
      </svg>
      <div class="flex items-baseline">
        <span class="text-4xl font-thin uppercase tracking-widest text-white">e</span>
        <span class="text-4xl font-thin uppercase tracking-widest text-white ml-1">r</span>
      </div>
    </div>

    <div class="flex flex-col items-center leading-none space-y-3">
      <span class="text-2xl font-thin uppercase tracking-[0.8em] ml-[0.8em] text-white/90">Gym</span>
      <span class="text-2xl pb-24 font-thin uppercase tracking-[0.8em] ml-[0.8em] text-white/90">Cards</span>
    </div>
  </div>
</template>

<style scoped>
@keyframes neon-flicker {
  0%, 18%, 22%, 25%, 53%, 57%, 100% { 
    opacity: 1; 
    filter: drop-shadow(0 0 15px #ccff00); 
  }
  20%, 24%, 55% { 
    opacity: 0.3; 
    filter: none; 
  }
}
.neon-bolt {
  animation: neon-flicker 4s infinite;
}
</style>