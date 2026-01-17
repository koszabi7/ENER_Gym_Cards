<template>
  <div class="relative min-h-screen bg-[#020617] text-white font-['Inter'] overflow-x-hidden">
    
    <div class="absolute inset-0 min-h-full bg-texture pointer-events-none z-[1]"></div>

    <div class="absolute top-0 left-0 w-full min-h-full z-0 pointer-events-none overflow-hidden">
      <div class="absolute top-[15%] left-[10%] w-[800px] h-[800px] bg-[#ccff00]/10 blur-[120px] rounded-full animate-float-slow"></div>
      
      <div class="absolute top-[45%] right-[5%] w-[500px] h-[500px] bg-[#ccff00]/15 blur-[100px] rounded-full animate-float-medium"></div>
      
      <div class="absolute top-[80%] left-[15%] w-[600px] h-[600px] bg-[#ccff00]/5 blur-[130px] rounded-full animate-float-slow" style="animation-delay: -5s;"></div>
    </div>

    <div class="relative z-10">
      <header class="min-h-screen flex flex-col items-center justify-center px-6 relative overflow-hidden">
        <div class="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[500px] h-[500px] bg-[#ccff00]/5 blur-[120px] rounded-full"></div>
        
        <NeonLogo class="scale-150 mb-16" />

        <h1 class="text-5xl md:text-8xl font-black uppercase tracking-tighter italic text-center leading-none mb-6">
          Adatvezérelt <br>
          <span class="text-[#ccff00] drop-shadow-[0_0_15px_#ccff00]">energia</span>
        </h1>
        
        <p class="max-w-2xl text-slate-400 text-lg md:text-xl font-light text-center mb-10 leading-relaxed">
          Mérnöki precizitású marketing és AI alapú vendégmegtartás. <br class="hidden md:block">
          Növeld a profitot a meglévő adataid segítségével.
        </p>

        <a href="#pilot" class="bg-[#ccff00] text-black font-black px-10 py-5 rounded-2xl uppercase tracking-widest hover:scale-110 hover:shadow-[0_0_30px_rgba(204,255,0,0.4)] transition-all duration-300">
          Ingyenes Pilot Igénylése
        </a>
      </header>

      <main class="max-w-6xl mx-auto px-6 space-y-32 pb-32">
        <section class="text-center space-y-6">
          <h2 class="text-3xl pt-12 md:text-5xl font-bold uppercase italic tracking-tighter">Miért mennek el a vendégeid?</h2>
          <div class="grid md:grid-cols-2 gap-12 items-center text-left mt-12">
            <div class="glass-card p-8 rounded-[30px] border border-white/5 bg-gradient-to-br from-white/5 to-transparent">
              <div class="text-5xl font-black text-[#ccff00] mb-2">50%</div>
              <p class="text-slate-300">A vendégek fele 6 hónapon belül lemorzsolódik. A legtöbb terem "vakvágányon" mozog: gyűjtik az adatokat, de nem állítják meg a távozókat.</p>
            </div>
            <div class="text-slate-400 text-lg italic border-l-2 border-[#ccff00] pl-6">
              "A célunk, hogy az edzőtermed ne csak egy hely legyen, hanem egy intelligens rendszer, ami ismeri a vendégeit."
            </div>
          </div>
        </section>

        <section class="space-y-20">
          <div class="flex flex-col md:flex-row gap-12 items-center">
            <div class="flex-1 space-y-6">
              <div class="text-[#ccff00] text-xs uppercase tracking-[0.3em] font-bold">Megoldás 01 — Marketing</div>
              <h3 class="text-4xl font-bold italic uppercase tracking-tighter">ENER Social</h3>
              <p class="text-slate-400 text-lg">A Spotify Wrapped mintájára készült havi összesítő kártyák. Ingyen reklám, amit a vendégeid imádni fognak és büszkén osztanak meg.</p>
              <ul class="space-y-2 text-sm text-slate-300">
                <li class="flex items-center gap-2"><span class="text-[#ccff00]">✔</span> Virális terjedés Instagramon</li>
                <li class="flex items-center gap-2"><span class="text-[#ccff00]">✔</span> Nulla forint hirdetési költség</li>
              </ul>
            </div>
            <div class="flex-1 w-full h-80 glass-card rounded-[40px] flex items-center justify-center relative overflow-hidden group">
               <div class="absolute inset-0 bg-[#ccff00]/5 group-hover:bg-[#ccff00]/10 transition-colors"></div>
               <div class="relative bg-black p-8 rounded-2xl border border-white/10 shadow-2xl rotate-3 group-hover:rotate-0 transition-transform duration-500">
                  <div class="flex items-center gap-3 mb-6 border-b border-white/10 pb-4">
                    <div class="w-10 h-10 bg-[#ccff00] rounded-full flex items-center justify-center text-black font-black text-xs">E</div>
                    <div class="text-[10px] uppercase tracking-widest">Januári Összesítő</div>
                  </div>
                  <div class="text-4xl font-black text-[#ccff00] mb-1">12 EDZÉS</div>
                  <div class="text-xs uppercase tracking-widest text-slate-400">Kovács János — Flex Gym</div>
               </div>
            </div>
          </div>
        </section>

        <section id="pilot" class="pt-20 border-t border-white/5 flex flex-col items-center">
          <div class="text-center mb-16 space-y-4">
            <h2 class="text-4xl md:text-6xl font-black uppercase italic">Csatlakozz a Pilot-hoz</h2>
            <p class="text-slate-400 max-w-xl mx-auto italic text-center">
              A Pilot időszak díjmentes. Jelenleg <span class="text-[#ccff00] font-bold">már csak 3 hely</span> maradt az első körben.
            </p>
          </div>

          <div class="max-w-md w-full glass-card p-10 rounded-[40px] shadow-2xl border border-white/5">
            <form @submit.prevent="handleSubmit" class="space-y-4">
              <input v-model="form.name" type="text" placeholder="Teljes név" required class="custom-input w-full p-4 rounded-2xl text-sm">
              <input v-model="form.email" type="email" placeholder="E-mail cím" required class="custom-input w-full p-4 rounded-2xl text-sm">
              <input v-model="form.gym_name" type="text" placeholder="Edzőterem / Szervezet" required class="custom-input w-full p-4 rounded-2xl text-sm">
              
              <div class="space-y-1">
                <label class="text-[10px] uppercase tracking-widest text-slate-500 ml-2">Preferált időpont a bemutatóhoz</label>
                <input v-model="form.preferred_date" type="datetime-local" required class="custom-input w-full p-4 rounded-2xl text-sm">
              </div>
              
              <textarea v-model="form.message" placeholder="Üzenet (opcionális)" class="custom-input w-full p-4 rounded-2xl text-sm h-24"></textarea>
              
              <button type="submit" :disabled="loading" class="submit-btn w-full bg-[#ccff00] text-black font-bold py-4 rounded-2xl transition-all uppercase tracking-widest text-xs">
                {{ loading ? 'Adatok rögzítése...' : 'Ingyenes Pilot Igénylése' }}
              </button>
            </form>
            <p v-if="status.text" :style="{ color: status.color }" class="mt-6 text-center text-[10px] font-bold uppercase tracking-widest">
              {{ status.text }}
            </p>
          </div>
        </section>
      </main>

      <footer class="py-12 border-t border-white/5 text-center text-[10px] text-slate-600 uppercase tracking-[0.4em]">
        © 2026 ENER Gym Cards. Minden jog fenntartva. Szellemi tulajdon.
      </footer>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'
import NeonLogo from './components/NeonLogo.vue'

const form = ref({ 
  name: '', 
  email: '', 
  gym_name: '', 
  preferred_date: '', 
  message: '' 
})

const loading = ref(false)
const status = ref({ text: '', color: '' })

const handleSubmit = async () => {
  loading.value = true
  status.value = { text: "Küldés folyamatban...", color: "white" }

  const payload = {
    name: form.value.name,
    email: form.value.email,
    gym_name: form.value.gym_name,
    preferred_time: form.value.preferred_date,
    message: form.value.message
  }

  try {
    await axios.post('http://localhost:8000/api/meeting/', payload)
    status.value = { text: "Sikeres jelentkezés! Hamarosan keresünk.", color: "#ccff00" }
    form.value = { name: '', email: '', gym_name: '', preferred_date: '', message: '' }
  } catch (err) {
    status.value = { text: "Hiba történt a mentés során.", color: "#ef4444" }
  } finally {
    loading.value = false
  }
}
</script>

<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@100;400;700;900&display=swap');

html {
  scroll-behavior: smooth;
}

/* MOZGÓ FOLT ANIMÁCIÓ DEFINÍCIÓJA */
@keyframes hero-blob {
  0% { transform: translate(0, 0) scale(1); }
  25% { transform: translate(40vw, 20vh) scale(1.2); }
  50% { transform: translate(20vw, 60vh) scale(0.9); }
  75% { transform: translate(-20vw, 30vh) scale(1.1); }
  100% { transform: translate(0, 0) scale(1); }
}

.animate-hero-blob {
  /* 20 másodperces lassú, elegáns úszás */
  animation: hero-blob 20s infinite linear;
}

.animate-blob {
animation: blob 8s infinite alternate ease-in-out;}

.animation-delay-2000 {
  animation-delay: 2s;
}

.animation-delay-4000 {
  animation-delay: 4s;
}

.glass-card {
  background: rgba(15, 23, 42, 0.7); /* Kicsit sötétebb kártyák a jobb kontrasztért */
  backdrop-filter: blur(20px);
}

.custom-input {
  background: rgba(255, 255, 255, 0.03) !important;
  border: 1px solid rgba(255, 255, 255, 0.08) !important;
  color: white !important;
  transition: all 0.3s ease;
}

.custom-input:focus {
  border-color: #ccff00 !important;
  outline: none;
  background: rgba(204, 255, 0, 0.02) !important;
}

.submit-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 10px 30px rgba(204, 255, 0, 0.2);
}

.submit-btn:active {
  transform: translateY(0);
}

/* --- ANIMÁCIÓK A FÜGGETLEN FOLTOKHOZ --- */
@keyframes float-slow {
  0% { transform: translate(0, 0) scale(1); }
  50% { transform: translate(200px, 120px) scale(1.5); } /* Növelve a kitérést is */
  100% { transform: translate(0, 0) scale(1); }
}

@keyframes float-medium {
  0% { transform: translate(0, 0); }
  50% { transform: translate(-240px, -160px); } /* Növelve a kitérést is */
  100% { transform: translate(0, 0); }
}

/* Osztályok hozzárendelése frissített időzítéssel */
.animate-float-slow {
  /* 18s -> 6s: Háromszoros sebesség */
  animation: float-slow 6s infinite ease-in-out;
}

.animate-float-medium {
  /* 12s -> 4s: Háromszoros sebesség */
  animation: float-medium 4s infinite ease-in-out;
}

.bg-texture {
  background-image: url('/smooth_tall_background.png'); 
  background-repeat: repeat;
  background-size: 110%;
  opacity: 0.15;
  pointer-events: none;
  z-index: 1;
  filter: brightness(1.4);
}
</style>