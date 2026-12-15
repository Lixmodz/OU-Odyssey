package org.nxnative.android;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.Intent;
import android.content.DialogInterface;
import android.content.SharedPreferences;
import android.net.Uri;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.provider.OpenableColumns;
import android.provider.DocumentsContract;
import android.database.Cursor;
import android.os.ParcelFileDescriptor;
import java.util.Locale;
import java.io.File;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.io.BufferedReader;
import java.io.FileReader;
import java.io.FileWriter;
import java.util.zip.ZipEntry;
import java.util.zip.ZipInputStream;

public final class SetupActivity extends Activity {
    private static final int GAME_FILE=1, GAME_FOLDER=2, KEYS=3, FW_FILE=4, FW_FOLDER=5, DRIVER=6;
    private SharedPreferences prefs;
    private TextView gameStatus, keysStatus, fwStatus, driverStatus, validationStatus;
    private static final int BG=0xFF0B1712, PANEL=0xFF14271E, GREEN=0xFF39C879, WHITE=0xFFF3F7F4, MUTED=0xFF9BAFA3;

    @Override public void onCreate(Bundle b) {
        super.onCreate(b);
        setRequestedOrientation(android.content.pm.ActivityInfo.SCREEN_ORIENTATION_PORTRAIT);
        getWindow().setStatusBarColor(BG); getWindow().setNavigationBarColor(BG);
        prefs=getSharedPreferences("odyssey_setup", MODE_PRIVATE);
        build();
    }
    private void build() {
        ScrollView scroll=new ScrollView(this); scroll.setFillViewport(true); scroll.setBackgroundColor(BG);
        LinearLayout root=new LinearLayout(this); root.setOrientation(LinearLayout.VERTICAL); root.setPadding(dp(22),dp(24),dp(22),dp(28));
        scroll.addView(root);
        TextView brand=text("OU-ODYSSEY",26,WHITE,true); root.addView(brand);
        TextView sub=text("Configuración del juego",14,MUTED,false); sub.setPadding(0,dp(4),0,dp(20)); root.addView(sub);
        gameStatus=card(root,"1. Juego","Selecciona el archivo NSP/XCI o la carpeta que lo contiene.","Elegir juego",new View.OnClickListener(){public void onClick(View v){chooseGame();}});
        keysStatus=card(root,"2. Prod Keys","Selecciona tu archivo prod.keys.","Seleccionar Prod Keys",new View.OnClickListener(){public void onClick(View v){pickFile(KEYS);}});
        fwStatus=card(root,"3. Firmware","Selecciona el archivo o la carpeta del firmware.","Seleccionar Firmware",new View.OnClickListener(){public void onClick(View v){chooseFirmware();}});
        driverStatus=card(root,"4. Driver Vulkan","Selecciona el paquete del driver (.zip) o una biblioteca compatible (.so).","Importar Driver Vulkan",new View.OnClickListener(){public void onClick(View v){pickFile(DRIVER);}});
        Button validate=new Button(this); validate.setText("Verificar archivos seleccionados"); validate.setAllCaps(false); validate.setOnClickListener(new View.OnClickListener(){public void onClick(View v){validateInputs();}}); root.addView(validate,new LinearLayout.LayoutParams(-1,dp(50)));
        validationStatus=text("Aún no se han verificado los archivos.",12,MUTED,false); validationStatus.setPadding(dp(4),dp(12),dp(4),dp(4)); root.addView(validationStatus);
        TextView note=text("Esta verificación solo comprueba acceso y formato. Todavía no extrae ni prepara el juego.",12,MUTED,false);
        note.setPadding(dp(4),dp(16),dp(4),dp(16)); root.addView(note);
        Button test=new Button(this); test.setText("Abrir motor / prueba"); test.setAllCaps(false); test.setOnClickListener(new View.OnClickListener(){public void onClick(View v){startActivity(new Intent(SetupActivity.this, Launcher.class));}});
        root.addView(test,new LinearLayout.LayoutParams(-1,dp(50)));
        refresh(); setContentView(scroll);
    }
    private TextView card(LinearLayout root,String title,String desc,String action,View.OnClickListener click){
        LinearLayout box=new LinearLayout(this); box.setOrientation(LinearLayout.VERTICAL); box.setPadding(dp(16),dp(14),dp(16),dp(14));
        GradientDrawable bg=new GradientDrawable(); bg.setColor(PANEL); bg.setCornerRadius(dp(16)); box.setBackground(bg);
        LinearLayout.LayoutParams bp=new LinearLayout.LayoutParams(-1,-2); bp.bottomMargin=dp(12); root.addView(box,bp);
        TextView h=text(title,17,WHITE,true); box.addView(h);
        TextView d=text(desc,12,MUTED,false); d.setPadding(0,dp(5),0,dp(9)); box.addView(d);
        TextView status=text("No seleccionado",12,MUTED,false); box.addView(status);
        Button b=new Button(this); b.setText(action); b.setAllCaps(false); b.setOnClickListener(click); box.addView(b,new LinearLayout.LayoutParams(-1,dp(46)));
        return status;
    }
    private void chooseGame(){
        new AlertDialog.Builder(this).setTitle("Seleccionar juego")
            .setItems(new String[]{"Elegir archivo NSP/XCI","Elegir carpeta del juego"},new DialogInterface.OnClickListener(){ public void onClick(DialogInterface d,int w){
                if(w==0) pickFile(GAME_FILE); else pickFolder(GAME_FOLDER);
            }}).setNegativeButton("Cancelar",null).show();
    }
    private void chooseFirmware(){
        new AlertDialog.Builder(this).setTitle("Seleccionar firmware")
            .setItems(new String[]{"Elegir archivo","Elegir carpeta"},new DialogInterface.OnClickListener(){ public void onClick(DialogInterface d,int w){
                if(w==0) pickFile(FW_FILE); else pickFolder(FW_FOLDER);
            }}).setNegativeButton("Cancelar",null).show();
    }
    private void pickFile(int req){
        Intent i=new Intent(Intent.ACTION_OPEN_DOCUMENT).addCategory(Intent.CATEGORY_OPENABLE).setType("*/*")
            .addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION|Intent.FLAG_GRANT_PERSISTABLE_URI_PERMISSION);
        startActivityForResult(i,req);
    }
    private void pickFolder(int req){
        Intent i=new Intent(Intent.ACTION_OPEN_DOCUMENT_TREE)
            .addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION|Intent.FLAG_GRANT_PERSISTABLE_URI_PERMISSION);
        startActivityForResult(i,req);
    }
    @Override protected void onActivityResult(int req,int result,Intent data){
        super.onActivityResult(req,result,data);
        if(result!=RESULT_OK||data==null||data.getData()==null)return;
        Uri u=data.getData();
        try{getContentResolver().takePersistableUriPermission(u,data.getFlags()&Intent.FLAG_GRANT_READ_URI_PERMISSION);}catch(Exception ignored){}
        String key=key(req); if(key==null)return;
        prefs.edit().putString(key,u.toString()).putString(key+"_name",displayName(u)).putBoolean(key+"_folder",req==GAME_FOLDER||req==FW_FOLDER).apply();
        refresh();
        if(req==DRIVER) importDriver(u,displayName(u));
    }
    private void importDriver(final Uri uri,final String display){
        validationStatus.setText("Importando driver Vulkan...");
        new Thread(new Runnable(){public void run(){
            String result=null;
            try{
                File base=getExternalFilesDir(null); if(base==null)throw new Exception("Almacenamiento privado no disponible.");
                File dir=new File(base,"drivers"); if(!dir.exists()&&!dir.mkdirs())throw new Exception("No se pudo crear la carpeta de drivers.");
                String low=display.toLowerCase(Locale.ROOT); File target=null;
                if(low.endsWith(".so")){
                    String safe=display.replaceAll("[^A-Za-z0-9._-]","_"); target=new File(dir,safe);
                    try(InputStream in=getContentResolver().openInputStream(uri);FileOutputStream out=new FileOutputStream(target)){
                        if(in==null)throw new Exception("No se pudo abrir la biblioteca.");
                        byte[] buf=new byte[65536];long total=0;int n;while((n=in.read(buf))!=-1){total+=n;if(total>209715200L)throw new Exception("La biblioteca supera 200 MB.");out.write(buf,0,n);}
                    }
                }else if(low.endsWith(".zip")){
                    try(InputStream raw=getContentResolver().openInputStream(uri);ZipInputStream zip=new ZipInputStream(raw)){
                        if(raw==null)throw new Exception("No se pudo abrir el ZIP.");
                        ZipEntry e;byte[] buf=new byte[65536];
                        while((e=zip.getNextEntry())!=null){
                            String n=e.getName();String leaf=n.substring(n.lastIndexOf('/')+1);
                            String ll=leaf.toLowerCase(Locale.ROOT);
                            if(!e.isDirectory()&&ll.endsWith(".so")&&(ll.contains("vulkan")||ll.contains("freedreno")||ll.contains("turnip"))){
                                String safe=leaf.replaceAll("[^A-Za-z0-9._-]","_");target=new File(dir,safe);
                                try(FileOutputStream out=new FileOutputStream(target)){long total=0;int k;while((k=zip.read(buf))!=-1){total+=k;if(total>209715200L)throw new Exception("La biblioteca supera 200 MB.");out.write(buf,0,k);}}
                                break;
                            }
                        }
                    }
                    if(target==null)throw new Exception("El ZIP no contiene una biblioteca .so.");
                }else throw new Exception("Selecciona un ZIP o una biblioteca .so.");
                File env=new File(base,"env.txt");StringBuilder lines=new StringBuilder();boolean replaced=false;
                if(env.exists())try(BufferedReader br=new BufferedReader(new FileReader(env))){String line;while((line=br.readLine())!=null){if(line.startsWith("DM_VK_DRIVER=")){if(!replaced){lines.append("DM_VK_DRIVER=drivers/").append(target.getName()).append((char)10);replaced=true;}}else lines.append(line).append((char)10);}}
                if(!replaced)lines.append("DM_VK_DRIVER=drivers/").append(target.getName()).append((char)10);
                try(FileWriter w=new FileWriter(env,false)){w.write(lines.toString());}
                result="Driver importado: "+target.getName();prefs.edit().putString("driver_imported",target.getAbsolutePath()).apply();
            }catch(Exception e){result="Error al importar driver: "+e.getMessage();}
            final String msg=result;runOnUiThread(new Runnable(){public void run(){validationStatus.setText(msg);validationStatus.setTextColor(msg.startsWith("Driver importado")?GREEN:0xFFFFB86B);}});
        }},"driver-import").start();
    }
    private String key(int req){
        switch(req){case GAME_FILE:case GAME_FOLDER:return "game";case KEYS:return "keys";case FW_FILE:case FW_FOLDER:return "firmware";case DRIVER:return "driver";default:return null;}
    }
    private String displayName(Uri u){
        String name=null;
        try(android.database.Cursor c=getContentResolver().query(u,new String[]{OpenableColumns.DISPLAY_NAME},null,null,null)){
            if(c!=null&&c.moveToFirst())name=c.getString(0);
        }catch(Exception ignored){}
        if(name==null||name.length()==0)name=u.getLastPathSegment();
        return name==null?"Elemento seleccionado":name;
    }
    private void refresh(){
        show(gameStatus,"game"); show(keysStatus,"keys"); show(fwStatus,"firmware"); show(driverStatus,"driver");
    }
    private void show(TextView view,String key){
        String name=prefs.getString(key+"_name",null);
        if(name==null){view.setText("○ No seleccionado");view.setTextColor(MUTED);}
        else{view.setText("✓ Seleccionado: "+name);view.setTextColor(GREEN);}
    }
    private void validateInputs(){
        String game=prefs.getString("game",null), keys=prefs.getString("keys",null);
        if(game==null||keys==null){validationStatus.setText("Falta seleccionar el juego y el archivo prod.keys.");validationStatus.setTextColor(0xFFFFB86B);return;}
        try{
            Uri gu=Uri.parse(game), ku=Uri.parse(keys);
            if(prefs.getBoolean("game_folder",false)){
                if(!containsGamePackage(gu)) throw new Exception("La carpeta no contiene NSP, XCI, NSZ, XCZ o NUP reconocible.");
            }else{
                String n=prefs.getString("game_name","");
                String low=n.toLowerCase(Locale.ROOT);
                if(!(low.endsWith(".nsp")||low.endsWith(".xci")||low.endsWith(".nsz")||low.endsWith(".xcz")||low.endsWith(".nup")))
                    throw new Exception("El archivo seleccionado no tiene una extensión de paquete compatible.");
                try(ParcelFileDescriptor fd=getContentResolver().openFileDescriptor(gu,"r")){if(fd==null)throw new Exception("No se puede abrir el archivo del juego.");}
            }
            try(ParcelFileDescriptor fd=getContentResolver().openFileDescriptor(ku,"r")){if(fd==null||fd.getStatSize()==0)throw new Exception("prod.keys está vacío o no se puede leer.");}
            validationStatus.setText("✓ Juego y prod.keys accesibles. Firmware y driver son opcionales para el flujo base de DroidPlay.\n\nTodavía falta integrar el extractor y el empaquetador Android; esta prueba no significa que el juego ya esté recopilado.");
            validationStatus.setTextColor(GREEN);
        }catch(Exception e){validationStatus.setText("No se pudo validar: "+e.getMessage());validationStatus.setTextColor(0xFFFFB86B);}
    }
    private boolean containsGamePackage(Uri tree) throws Exception{
        return scanTree(tree,DocumentsContract.getTreeDocumentId(tree),0);
    }
    private boolean scanTree(Uri tree,String parent,int depth) throws Exception{
        if(depth>8) return false;
        Uri children=DocumentsContract.buildChildDocumentsUriUsingTree(tree,parent);
        String[] cols={DocumentsContract.Document.COLUMN_DOCUMENT_ID,DocumentsContract.Document.COLUMN_DISPLAY_NAME,DocumentsContract.Document.COLUMN_MIME_TYPE};
        try(Cursor c=getContentResolver().query(children,cols,null,null,null)){
            if(c==null)return false;
            while(c.moveToNext()){
                String id=c.getString(0), n=c.getString(1), mime=c.getString(2);
                if(n==null)continue;
                String low=n.toLowerCase(Locale.ROOT);
                if(low.endsWith(".nsp")||low.endsWith(".xci")||low.endsWith(".nsz")||low.endsWith(".xcz")||low.endsWith(".nup"))return true;
                if("vnd.android.document/directory".equals(mime)&&id!=null&&scanTree(tree,id,depth+1))return true;
            }
        }
        return false;
    }
    private TextView text(String s,int size,int color,boolean bold){
        TextView t=new TextView(this);t.setText(s);t.setTextSize(size);t.setTextColor(color);
        if(bold)t.setTypeface(Typeface.DEFAULT,Typeface.BOLD);return t;
    }
    private int dp(float n){return (int)(n*getResources().getDisplayMetrics().density+0.5f);}
}
