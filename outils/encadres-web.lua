-- Encadrés de la collection, version web : même contenu que le PDF.
local TITRES = {
  methode="Méthode", attention="Attention", retenir="À retenir", interpretation="Interprétation",
  application="Application", enonce="Le problème", critique="Regard critique", donnees="Des données",
  vivante="Économie vivante", passerelles="Passerelles vers les autres volumes", reperes="Repères historiques",
}
local function en_ligne(s)
  if not s or s == "" then return pandoc.List({}) end
  local d = pandoc.read(s, "markdown")
  return d.blocks[1] and d.blocks[1].content or pandoc.List({})
end
local function bloc(classe, contenu) return pandoc.Div(contenu, pandoc.Attr("", {classe})) end

function Div(el)
  local a = el.attributes
  if el.classes:includes("jalon") then
    local lieu = en_ligne(a.lieu)
    local tete = pandoc.List({ pandoc.Span({pandoc.Str(a.an or "")}, pandoc.Attr("", {"an"})) })
    if #lieu > 0 then tete:insert(pandoc.Space()); tete:insert(pandoc.Span(lieu, pandoc.Attr("", {"lieu"}))) end
    local c = pandoc.List({ bloc("jalon-tete", { pandoc.Plain(tete) }) }); c:extend(el.content)
    return bloc("jalon", c)
  end
  if el.classes:includes("portrait") then
    local g = pandoc.List({})
    local f = a.image and io.open(a.image, "r") or nil
    if f then f:close(); g:insert(pandoc.Plain({ pandoc.Image(a.nom or "", "../" .. a.image, "", pandoc.Attr("", {"medaillon"})) }))
    else g:insert(bloc("medaillon", { pandoc.Plain({ pandoc.Str(a.initiales or "") }) })) end
    g:insert(bloc("p-nom", { pandoc.Plain(en_ligne(a.nom)) }))
    g:insert(bloc("p-dates", { pandoc.Plain(en_ligne(a.dates)) }))
    g:insert(bloc("p-lieux", { pandoc.Plain(en_ligne(a.lieux)) }))
    if a.credit and a.credit ~= "" then g:insert(bloc("p-credit", { pandoc.Plain(en_ligne(a.credit)) })) end
    return bloc("portrait", { bloc("p-fiche", g), bloc("p-texte", el.content) })
  end
  if el.classes:includes("sources") then
    local c = pandoc.List({ pandoc.Plain({ pandoc.Emph("Sources") }) }); c:extend(el.content); return bloc("sources", c)
  end
  if el.classes:includes("plusloin") then
    local c = pandoc.List({ pandoc.Plain({ pandoc.Emph("Pour aller plus loin") }) }); c:extend(el.content); return bloc("plusloin", c)
  end
  for _, k in ipairs(el.classes) do
    if TITRES[k] then
      local t = en_ligne(a.titre)
      if #t == 0 then t = pandoc.List({ pandoc.Str(TITRES[k]) })
      elseif k == "passerelles" then local u = pandoc.List({ pandoc.Str("Passerelles · ") }); u:extend(t); t = u end
      local c = pandoc.List({ bloc("enc-titre", { pandoc.Plain(t) }) }); c:extend(el.content)
      return pandoc.Div(c, pandoc.Attr(el.identifier, { "enc", "enc-" .. k }))
    end
  end
end
