package org.nxnative.android;

import android.app.Activity;
import android.content.Intent;
import android.content.pm.ActivityInfo;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.os.Bundle;
import android.view.Gravity;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.TextView;

public final class SetupActivity extends Activity {
    private static final int BG = 0xFF10131B;
    private static final int PANEL = 0xFF1B2230;
    private static final int ACCENT = 0xFFB7F34A;
    private static final int MUTED = 0xFFADB7C7;

    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_PORTRAIT);
        getWindow().setStatusBarColor(BG);
        getWindow().setNavigationBarColor(BG);

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setGravity(Gravity.CENTER);
        root.setPadding(dp(24), dp(28), dp(24), dp(28));
        root.setBackgroundColor(BG);

        TextView title = text("SUPER MARIO ODYSSEY", 25, Color.WHITE, true);
        title.setGravity(Gravity.CENTER);
        root.addView(title, new LinearLayout.LayoutParams(-1, -2));

        TextView subtitle = text("OU-ODYSSEY  •  NX2ARM", 13, MUTED, false);
        subtitle.setGravity(Gravity.CENTER);
        subtitle.setPadding(0, dp(10), 0, dp(26));
        root.addView(subtitle);

        LinearLayout panel = new LinearLayout(this);
        panel.setOrientation(LinearLayout.VERTICAL);
        panel.setGravity(Gravity.CENTER_HORIZONTAL);
        panel.setPadding(dp(20), dp(22), dp(20), dp(22));
        GradientDrawable shape = new GradientDrawable();
        shape.setColor(PANEL);
        shape.setCornerRadius(dp(20));
        panel.setBackground(shape);
        root.addView(panel, new LinearLayout.LayoutParams(-1, -2));

        TextView heading = text("Motor Android", 20, Color.WHITE, true);
        panel.addView(heading);
        TextView info = text("La base nx2ARM está integrada. Abre el motor para acceder a sus funciones de biblioteca y preparación.", 14, MUTED, false);
        info.setGravity(Gravity.CENTER);
        info.setPadding(0, dp(12), 0, dp(20));
        panel.addView(info);

        Button open = new Button(this);
        open.setText("ABRIR MOTOR");
        open.setAllCaps(false);
        open.setTextColor(0xFF17200A);
        open.setBackgroundTintList(android.content.res.ColorStateList.valueOf(ACCENT));
        open.setOnClickListener(v -> {
            Intent intent = new Intent();
            intent.setClassName(getPackageName(), "com.nx.android.MainActivity");
            startActivity(intent);
        });
        panel.addView(open, new LinearLayout.LayoutParams(-1, dp(54)));

        TextView footer = text("La pantalla de inicio es vertical; el motor y el juego usan su orientación propia.", 12, MUTED, false);
        footer.setGravity(Gravity.CENTER);
        footer.setPadding(0, dp(22), 0, 0);
        root.addView(footer);

        setContentView(root);
    }

    private TextView text(String value, int size, int color, boolean bold) {
        TextView view = new TextView(this);
        view.setText(value);
        view.setTextSize(size);
        view.setTextColor(color);
        if (bold) view.setTypeface(Typeface.DEFAULT, Typeface.BOLD);
        return view;
    }

    private int dp(float value) {
        return (int)(value * getResources().getDisplayMetrics().density + 0.5f);
    }
}
