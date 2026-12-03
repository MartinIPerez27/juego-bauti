package com.bauti.choque;

import android.app.Activity;
import android.speech.tts.TextToSpeech;
import android.speech.tts.UtteranceProgressListener;
import android.speech.tts.Voice;
import android.webkit.JavascriptInterface;
import java.util.Locale;
import java.util.Set;
import org.json.JSONArray;
import org.json.JSONObject;
import android.os.Bundle;
import android.view.View;
import android.view.WindowManager;
import android.webkit.WebChromeClient;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

/** Envoltorio mínimo: una WebView que abre el juego guardado dentro de la app (todo funciona sin internet). */
public class MainActivity extends Activity {
    private WebView web;
    private Tts tts;

    /** Puente a la voz de Android (TextToSpeech): el WebView no lista las voces instaladas, así que el juego las pide acá. */
    public class Tts {
        private TextToSpeech engine;
        private volatile boolean ready = false;
        private volatile String current = "";
        private volatile boolean busy = false;
        private int seq = 0;

        Tts() {
            engine = new TextToSpeech(MainActivity.this, status -> {
                if (status == TextToSpeech.SUCCESS) {
                    try { engine.setLanguage(new Locale("es", "AR")); } catch (Exception e) { }
                    engine.setOnUtteranceProgressListener(new UtteranceProgressListener() {
                        @Override public void onStart(String id) { }
                        @Override public void onDone(String id) { if (id.equals(current)) busy = false; }
                        @Override public void onError(String id) { if (id.equals(current)) busy = false; }
                        @Override public void onStop(String id, boolean interrupted) { if (id.equals(current)) busy = false; }
                    });
                    ready = true;
                }
            });
        }

        @JavascriptInterface public boolean ready() { return ready; }

        /** Voces en español instaladas, como lista JSON: [{name, lang, net}]. */
        @JavascriptInterface public String voices() {
            JSONArray a = new JSONArray();
            if (!ready) return a.toString();
            try {
                Set<Voice> vs = engine.getVoices();
                if (vs != null) for (Voice v : vs) {
                    if (!"es".equals(v.getLocale().getLanguage())) continue;
                    JSONObject o = new JSONObject();
                    o.put("name", v.getName()); o.put("lang", v.getLocale().toString()); o.put("net", v.isNetworkConnectionRequired());
                    a.put(o);
                }
            } catch (Exception e) { }
            return a.toString();
        }

        @JavascriptInterface public void speak(String text, String voice, float rate) {
            if (!ready) return;
            try {
                if (voice != null && voice.length() > 0) {
                    for (Voice v : engine.getVoices()) if (v.getName().equals(voice)) { engine.setVoice(v); break; }
                }
                engine.setSpeechRate(rate); engine.setPitch(1f);
                current = "u" + (++seq); busy = true;
                if (engine.speak(text, TextToSpeech.QUEUE_FLUSH, null, current) != TextToSpeech.SUCCESS) busy = false;
            } catch (Exception e) { busy = false; }
        }

        @JavascriptInterface public boolean speaking() { return busy; }
        @JavascriptInterface public void stop() { try { busy = false; engine.stop(); } catch (Exception e) { } }
        void shutdown() { try { engine.stop(); engine.shutdown(); } catch (Exception e) { } }
    }

    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        web = new WebView(this);
        setContentView(web);
        tts = new Tts();
        web.addJavascriptInterface(tts, "AndroidTTS");
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setAllowFileAccess(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setSupportZoom(false);
        s.setBuiltInZoomControls(false);
        web.setBackgroundColor(0xFF0B0E33);
        web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        web.setWebViewClient(new WebViewClient());
        web.setWebChromeClient(new WebChromeClient());
        web.loadUrl("file:///android_asset/www/index.html");
        immersive();
    }

    private void immersive() {
        web.setSystemUiVisibility(View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION
                | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
                | View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY);
    }

    @Override
    public void onWindowFocusChanged(boolean hasFocus) {
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus) immersive();
    }

    /** El botón atrás abre el "¿SALIR DE LA PARTIDA?" del juego (si hay partida) y no cierra la app por accidente. */
    @Override
    public void onBackPressed() {
        web.evaluateJavascript("(function(){var c=document.querySelector('#conf.on #c-no');if(c){c.click();return}"
                + "var d=document.querySelector('#deckv.on #deckx');if(d){d.click();return}"
                + "var l=document.querySelector('#vlist.on #vlx');if(l){l.click();return}"
                + "var b=document.querySelector('.screen.on [data-exit]');if(b){b.click();return}"
                + "var v=document.querySelector('.screen.on .back');if(v)v.click();})()", null);
    }

    @Override protected void onDestroy() { if (tts != null) tts.shutdown(); super.onDestroy(); }
    @Override protected void onPause() { super.onPause(); web.onPause(); }
    @Override protected void onResume() { super.onResume(); web.onResume(); }
}
