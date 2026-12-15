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
import java.util.HashSet;
import java.util.Set;
import java.io.File;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.io.BufferedReader;
import java.io.FileReader;
import java.io.FileWriter;
import java.util.zip.ZipEntry;
import java.util.zip.ZipInputStream;

public final class SetupActivity extends Activity {
    private static final int GAME_FILE=1, GAME_FOLDER=2, KEYS=3, FW_FILE=4, FW_FOLDER=5, DRIVER=6, PREPARED_FOLDER=7;
    private SharedPreferences prefs;
    private TextView gameStatus, keysStatus, fwStatus, driverStatus, validationStatus, preparedStatus;\n    private Uri preparedTree;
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
        TextView preparedTitle=text("Comprobación de carpeta ya preparada",17,WHITE,true); preparedTitle.setPadding(0,dp(20),0,dp(6)); root.addView(preparedTitle);
        TextView preparedDesc=text("Para revisar una carpeta que ya contiene archivos adaptados para Android. No extrae ni modifica paquetes.",12,MUTED,false); root.addView(preparedDesc);
        Button preparedButton=new Button(this); preparedButton.setText("Seleccionar carpeta preparada"); preparedButton.setAllCaps(false); preparedButton.setOnClickListener(new View.OnClickListener(){public void onClick(View v){pickFolder(PREPARED_FOLDER);}}); root.addView(preparedButton,new LinearLayout.LayoutParams(-1,dp(48)));
        preparedStatus=text("Aún no se ha comprobado una carpeta preparada.",12,MUTED,false); preparedStatus.setPadding(dp(4),dp(10),dp(4),dp(4)); root.addView(preparedStatus);\n        Button importPrepared=new Button(this); importPrepared.setText("Importar carpeta preparada al motor"); importPrepared.setAllCaps(false); importPrepared.setOnClickListener(new View.OnClickListener(){public void onClick(View v){copyPreparedFolder();}}); root.addView(importPrepared,new LinearLayout.LayoutParams(-1,dp(50)));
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
        if(req==PREPARED_FOLDER){ preparedTree=u; prefs.edit().putString("prepared_tree",u.toString()).apply(); inspectPreparedFolder(u); return; }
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
    private void copyPreparedFolder(){
        if(preparedTree==null){String saved=prefs.getString("prepared_tree",null);if(saved!=null)preparedTree=Uri.parse(saved);}
        if(preparedTree==null){preparedStatus.setText("Primero selecciona y comprueba una carpeta preparada.");preparedStatus.setTextColor(0xFFFFB86B);return;}
        preparedStatus.setText("Importando carpeta al almacenamiento del motor…");preparedStatus.setTextColor(MUTED);
        final Uri tree=preparedTree;
        new Thread(new Runnable(){public void run(){
            String report;
            File stage=null, target=null, backup=null;
            try{
                File base=getExternalFilesDir(null);if(base==null)throw new Exception("Almacenamiento externo privado no disponible.");
                File games=new File(base,"games");if(!games.exists()&&!games.mkdirs())throw new Exception("No se pudo crear games/.");
                target=new File(games,"0100000000010000");
                stage=new File(games,".0100000000010000.importing");
                backup=new File(games,".0100000000010000.previous");
                deleteTree(stage);if(!stage.mkdirs())throw new Exception("No se pudo crear la carpeta temporal.");
                copyDocumentTree(tree,DocumentsContract.getTreeDocumentId(tree),stage,0);
                File fixups=new File(stage,"code/main.fixups.tsv"), nacp=new File(stage,"control.nacp");
                if(!fixups.isFile()||fixups.length()==0)throw new Exception("La carpeta importada no contiene code/main.fixups.tsv válido.");
                if(!nacp.isFile()||nacp.length()==0)throw new Exception("La carpeta importada no contiene control.nacp válido.");
                File romfsImage=new File(stage,"RomFS.img"),romfsDir=new File(stage,"RomFS");
                boolean hasRomfs=(romfsImage.isFile()&&romfsImage.length()>0)||(romfsDir.isDirectory()&&romfsDir.list()!=null&&romfsDir.list().length>0);
                deleteTree(backup);
                if(target.exists()&&!target.renameTo(backup))throw new Exception("No se pudo respaldar la carpeta anterior; no se modificó.");
                if(!stage.renameTo(target)){
                    if(backup.exists())backup.renameTo(target);
                    throw new Exception("No se pudo colocar la carpeta en games/0100000000010000.");
                }
                deleteTree(backup);
                report="✓ Carpeta importada en games/0100000000010000.\n"+(hasRomfs?"✓ RomFS detectado.":"⚠ No se detectó RomFS.img ni una carpeta RomFS con contenido.")+"\nEl launcher ya puede inspeccionar esta carpeta; esto no garantiza que el juego arranque.";
            }catch(Exception e){if(stage!=null)deleteTree(stage);report="No se pudo importar: "+e.getMessage();}
            final String result=report;
            runOnUiThread(new Runnable(){public void run(){preparedStatus.setText(result);preparedStatus.setTextColor(result.startsWith("✓")?GREEN:0xFFFFB86B);}});
        }},"prepared-folder-import").start();
    }
    private void copyDocumentTree(Uri tree,String parent,File destination,int depth) throws Exception{
        if(depth>32)throw new Exception("La estructura supera 32 niveles.");
        Uri children=DocumentsContract.buildChildDocumentsUriUsingTree(tree,parent);
        String[] cols={DocumentsContract.Document.COLUMN_DOCUMENT_ID,DocumentsContract.Document.COLUMN_DISPLAY_NAME,DocumentsContract.Document.COLUMN_MIME_TYPE};
        try(Cursor c=getContentResolver().query(children,cols,null,null,null)){
            if(c==null)throw new Exception("No se pudo leer una carpeta del origen.");
            while(c.moveToNext()){
                String id=c.getString(0),name=c.getString(1),mime=c.getString(2);
                if(name==null||name.length()==0||name.equals(".")||name.equals("..")||name.indexOf('/')>=0||name.indexOf('\\\\')>=0)throw new Exception("Nombre de archivo o carpeta no válido.");
                File out=new File(destination,name);
                String canonical=out.getCanonicalPath(),root=destination.getCanonicalPath()+File.separator;
                if(!canonical.startsWith(root))throw new Exception("Ruta fuera de la carpeta de destino.");
                if("vnd.android.document/directory".equals(mime)){
                    if(!out.exists()&&!out.mkdirs())throw new Exception("No se pudo crear: "+name);
                    copyDocumentTree(tree,id,out,depth+1);
                }else{
                    Uri doc=DocumentsContract.buildDocumentUriUsingTree(tree,id);
                    try(InputStream in=getContentResolver().openInputStream(doc);FileOutputStream stream=new FileOutputStream(out)){
                        if(in==null)throw new Exception("No se pudo abrir: "+name);
                        byte[] buffer=new byte[65536];int n;while((n=in.read(buffer))!=-1)stream.write(buffer,0,n);
                    }
                }
            }
        }
    }
    private void deleteTree(File f){
        if(f==null||!f.exists())return;
        if(f.isDirectory()){File[] children=f.listFiles();if(children!=null)for(File child:children)deleteTree(child);}
        f.delete();
    }
    private void inspectPreparedFolder(final Uri tree){
        preparedStatus.setText("Revisando estructura de la carpeta…"); preparedStatus.setTextColor(MUTED);
        new Thread(new Runnable(){public void run(){
            String report;
            try{
                Set<String> paths=new HashSet<String>(); collectTreePaths(tree,DocumentsContract.getTreeDocumentId(tree),"",0,paths);
                boolean fixups=false, romfs=false, metadata=false, control=false, icon=false, defaults=false, shaders=false; int files=0;
                for(String p:paths){
                    String low=p.toLowerCase(Locale.ROOT);
                    if(!p.endsWith("/"))files++;
                    if(low.equals("code/main.fixups.tsv"))fixups=true;
                    if(low.equals("romfs.img")||low.startsWith("romfs/"))romfs=true;
                    if(low.equals("game.json"))metadata=true;
                    if(low.equals("control.nacp"))control=true;
                    if(low.equals("icon.jpg"))icon=true;
                    if(low.equals("defaults.txt"))defaults=true;
                    if(low.startsWith("spv/"))shaders=true;
                }
                StringBuilder b=new StringBuilder("Carpeta revisada: ").append(files).append(" archivos detectados.\\n");
                b.append(fixups?"✓ code/main.fixups.tsv detectado.":"✗ Falta code/main.fixups.tsv (requisito del launcher).").append("\\n");
                b.append(romfs?"✓ RomFS detectado.":"✗ No se detectó RomFS.img ni carpeta RomFS/.").append("\\n");
                b.append(control?"✓ control.nacp encontrado.":"✗ Falta control.nacp (nombre y versión del juego).").append("\\n");
                b.append(metadata?"✓ game.json encontrado.":"• game.json no detectado; se usa para metadatos adicionales de RomFS.").append("\\n");
                b.append(icon?"✓ icon.jpg encontrado.":"• icon.jpg opcional/no detectado.").append("\\n");
                b.append(defaults?"✓ defaults.txt encontrado.":"• defaults.txt opcional/no detectado.").append("\\n");
                b.append(shaders?"✓ Carpeta spv/ detectada.":"• spv/ no detectada.").append("\\n");
                b.append("DroidPlay busca la carpeta en games/<ID>/ y requiere code/main.fixups.tsv y control.nacp para listarla. La APK también debe incluir libdmhost_<ID>.so. La inspección no demuestra que el juego pueda arrancar.");
                report=b.toString();
            }catch(Exception e){report="No se pudo revisar la carpeta: "+e.getMessage();}
            final String result=report;
            runOnUiThread(new Runnable(){public void run(){preparedStatus.setText(result);preparedStatus.setTextColor(result.startsWith("Carpeta revisada")?GREEN:0xFFFFB86B);}});
        }},"prepared-folder-inspector").start();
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
        String game=prefs.getString("game",null);
        if(game==null){validationStatus.setText("Selecciona primero el juego.");validationStatus.setTextColor(0xFFFFB86B);return;}
        try{
            Uri gu=Uri.parse(game); boolean needsKeys=true; boolean validGame=false;
            if(prefs.getBoolean("game_folder",false)){
                Set<String> paths=new HashSet<String>();
                collectTreePaths(gu,DocumentsContract.getTreeDocumentId(gu),"",0,paths);
                boolean dump=hasDumpLayout(paths);
                boolean nup=hasPackage(paths,".nup");
                boolean pkg=hasPackage(paths,".nsp")||hasPackage(paths,".xci")||hasPackage(paths,".nsz")||hasPackage(paths,".xcz");
                validGame=dump||nup||pkg; needsKeys=!dump&&!nup;
                if(!validGame)throw new Exception("No se encontró un NSP/XCI/NUP ni la estructura dump base/exefs + romfs o updates.");
            }else{
                String n=prefs.getString("game_name","");
                String low=n.toLowerCase(Locale.ROOT);
                if(low.endsWith(".nup")){validGame=true;needsKeys=false;}
                else if(low.endsWith(".nsp")||low.endsWith(".xci")||low.endsWith(".nsz")||low.endsWith(".xcz"))validGame=true;
                else throw new Exception("Formato no compatible. Usa NSP, XCI, NSZ, XCZ o NUP.");
                try(ParcelFileDescriptor fd=getContentResolver().openFileDescriptor(gu,"r")){if(fd==null||fd.getStatSize()<=0)throw new Exception("El archivo del juego está vacío o no se puede leer.");}
            }
            if(needsKeys){
                String keys=prefs.getString("keys",null);
                if(keys==null)throw new Exception("Este formato necesita seleccionar prod.keys.");
                try(ParcelFileDescriptor fd=getContentResolver().openFileDescriptor(Uri.parse(keys),"r")){if(fd==null||fd.getStatSize()<=0)throw new Exception("prod.keys está vacío o no se puede leer.");}
            }
            validationStatus.setText("✓ Entrada del juego reconocida. "+(needsKeys?"prod.keys accesible.":"No se requieren prod.keys para NUP/dump preparado.")+" Firmware opcional; DroidPlay no lo consume en este flujo.\n\nEsto solo valida la entrada: aún falta portar el extractor, el empaquetador RomFS, el parcheador NSO y el traductor SPIR-V a Android.");
            validationStatus.setTextColor(GREEN);
        }catch(Exception e){validationStatus.setText("No se pudo validar: "+e.getMessage());validationStatus.setTextColor(0xFFFFB86B);}
    }
    private boolean hasPackage(Set<String> paths,String ext){
        for(String p:paths)if(p.toLowerCase(Locale.ROOT).endsWith(ext))return true;
        return false;
    }
    private boolean hasDumpLayout(Set<String> p){
        boolean direct=p.contains("exefs/main.npdm")&&p.contains("exefs/main")&&p.contains("romfs/");
        boolean base=p.contains("base/exefs/main.npdm")&&p.contains("base/exefs/main")&&p.contains("base/romfs/");
        if(direct||base)return true;
        for(String x:p)if(x.matches("updates/[0-9]+/exefs/main.npdm")){
            String root=x.substring(0,x.indexOf("/exefs/"));
            if(p.contains(root+"/exefs/main")&&p.contains(root+"/romfs/"))return true;
        }
        return false;
    }
    private void collectTreePaths(Uri tree,String parent,String prefix,int depth,Set<String> out) throws Exception{
        if(depth>12)return;
        Uri children=DocumentsContract.buildChildDocumentsUriUsingTree(tree,parent);
        String[] cols={DocumentsContract.Document.COLUMN_DOCUMENT_ID,DocumentsContract.Document.COLUMN_DISPLAY_NAME,DocumentsContract.Document.COLUMN_MIME_TYPE};
        try(Cursor c=getContentResolver().query(children,cols,null,null,null)){
            if(c==null)throw new Exception("No se pudo leer la carpeta seleccionada.");
            while(c.moveToNext()){
                String id=c.getString(0),name=c.getString(1),mime=c.getString(2);
                if(name==null)continue;
                String path=prefix+name;
                if("vnd.android.document/directory".equals(mime)){
                    out.add(path+"/");
                    if(id!=null)collectTreePaths(tree,id,path+"/",depth+1,out);
                }else out.add(path);
            }
        }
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
