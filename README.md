# Geochemical Modelling Tools

An open-source scientific software project for geochemical data analysis, mineral evolution, isotope fractionation, and magmatic-hydrothermal process modelling.

## 1. Scientific objectives

The primary objective is to develop reproducible computational tools to investigate the evolution of peralkaline magmatic systems, with particular emphasis on rare earth elements (REE), high-field-strength elements (HFSE), and lithium isotopes.

The initial geological application is the Siwana Ring Complex, Rajasthan, India, within the Malani Igneous Suite.

The project aims to connect whole-rock geochemistry, mineral chemistry, petrographic observations, thermodynamic calculations, experimental constraints, and kinetic modelling.

## 2. Modelling systems

### A. Lithium isotope modelling
- Rayleigh fractional crystallization.
- Mineral-melt lithium partitioning.
- Equilibrium and kinetic isotope fractionation.
- Melt-fluid lithium isotope fractionation.
- Diffusion and concentration profiles.
- Isotope and elemental mass balance.

### B. REE-HFSE magmatic evolution
- Fractional crystallization and trace-element evolution.
- Mineral-melt partition coefficients.
- Variable bulk partition coefficients.
- REE and HFSE enrichment and depletion.
- Accessory mineral saturation and precipitation.
- Zircon, eudialyte and pyrochlore stability.
- Effects of melt composition and volatile saturation.

### C. Aqueous speciation and fluid chemistry
- REE chloride, fluoride, carbonate and hydroxyl complexes.
- Zr, Nb, Ta and Ti aqueous complexation.
- Temperature- and pressure-dependent speciation.
- Effects of pH, salinity, ligand activity and redox conditions.
- Mineral solubility and saturation indices.

### D. Thermodynamic and experimental modelling
- Mineral-fluid and melt-fluid equilibrium.
- Gibbs free-energy-based phase stability.
- Mineral dissolution and precipitation.
- Thermodynamic database integration.
- Experimental solubility constraints.
- Sensitivity analysis and uncertainty propagation.

### E. Magmatic-hydrothermal evolution
- Fluid exsolution and melt-fluid partitioning.
- Fluid-rock interaction.
- Mineral dissolution and reprecipitation.
- Amphibole-clinopyroxene-aegirine transformations.
- Eudialyte and pyrochlore alteration.
- Formation of secondary REE-HFSE minerals.
- Reaction-path and elemental mass-balance modelling.

### F. Kinetic and diffusion modelling
- Lithium and trace-element diffusion.
- Mineral zoning and re-equilibration.
- Reaction-front propagation.
- Diffusion-controlled versus interface-controlled replacement.
- Time-temperature constraints on mineral evolution.

### G. Mineral paragenesis reconstruction
- Integration of mineral chemistry and petrographic textures.
- Comparison of competing mineral evolution sequences.
- Identification of possible primary and secondary mineral assemblages.
- Testing of reaction pathways against thermodynamic and geochemical constraints.
- Quantitative evaluation of mineral-scale and whole-rock mass balance.


## 3. Mineral systems of interest

The mineral database is designed to accommodate a diverse range of primary magmatic, late-magmatic and hydrothermal REE-HFSE-bearing phases.

### A. Primary and early magmatic phases
- Monazite
- Apatite
- Allanite
- Eudialyte-group minerals
- Vlasovite
- Zircon

### B. Zr-Y-HREE silicates and zirconosilicates
- Vlasovite
- Catapleiite
- Calciocatapleiite
- Elpidite
- Gittinsite
- Zircon
- Zr-Y-HREE-bearing fluorosilicates

### C. REE fluorocarbonates and silicates
- Bastnasite-(Ce)
- Bastnasite-(Y)
- Synchysite
- Parisite
- Cerite
- Allanite
- Other REE fluorocarbonates

### D. Nb-Ti-Y-REE-bearing oxides
- Pyrochlore-group minerals
- Pyrochlore-Ce
- Polycrase-ceriopyrochlore
- Nb-rich titanite (sphene)
- Other Nb-Ti-Y-REE-bearing oxide phases

### E. Chevkinite-group and complex REE minerals
- Chevkinite-group minerals
- Cerium-thorium silicates
- Complex HREE-rich silicates
- Other compositionally complex REE-bearing phases

### F. Additional mineral groups
- REE phosphates
- REE silicates
- REE fluorocarbonates
- HFSE oxides and silicates
- Secondary alteration and replacement minerals

Mineral identification, chemical classification and paragenetic assignment will be maintained as separate attributes. Mineral species and solid-solution compositions will not be assumed from bulk chemistry alone.

## 4. Mineral database and paragenetic classification

The software will progressively develop a mineral database containing:

- Mineral formula and compositional range.
- Major and trace element site occupancy.
- REE and HFSE concentrations.
- Mineral-melt and mineral-fluid partition coefficients.
- Thermodynamic properties and data sources.
- Experimental stability fields.
- Solubility and dissolution constraints.
- Replacement textures and observed mineral associations.
- Primary, late-magmatic and hydrothermal interpretations.
- Analytical and identification confidence.

Different generations of the same mineral species will be treated separately wherever chemical zoning or textural evidence supports this distinction.

Mineral paragenesis will be evaluated using petrographic relationships, mineral chemistry, mass balance, thermodynamic stability and kinetic constraints.


## 5. Computational approach

The project will combine custom Python implementations with established geochemical modelling tools and experimentally constrained thermodynamic databases.

Potential integrations include:

- GEMS / GEM-Selektor and GEMSFITS.
- PHREEQC and suitable REE thermodynamic databases.
- SUPCRT-based thermodynamic datasets.
- Published experimental mineral solubility and partitioning data.

All calculations should document their governing equations, thermodynamic datasets, assumptions, parameter sources and applicable temperature-pressure ranges.

## 6. Scientific validation

The software will prioritize:

- Elemental and isotopic mass conservation.
- Thermodynamic consistency.
- Experimental validation.
- Reproducibility.
- Sensitivity and uncertainty analysis.
- Explicit identification of limitations in available thermodynamic data.

Equilibrium predictions will not automatically be interpreted as geological reaction sequences. Kinetic constraints, mineral textures and observed replacement relationships must also be considered.

## 7. Development status

Early development.

The initial lithium Rayleigh fractionation calculator is under development. Additional modelling modules will be implemented progressively, with validation against published experimental and natural-system datasets.

## 8. References and scientific foundations

- Nikolenko et al. (2024), Magmatic stability of eudialyte-group minerals and element distribution between EGM and peralkaline melts. https://doi.org/10.1016/j.lithos.2024.107839
- Maciag et al. (2025), Quantification of REE aqua ions and chloride species in aqueous fluids by in situ Raman spectroscopy. https://doi.org/10.1016/j.chemgeo.2025.122684
- Pan et al. (2024), Optimized thermodynamic properties of REE aqueous species and experimental database for REE phosphate solubility. https://doi.org/10.1016/j.chemgeo.2023.121817
- Siwana peralkaline granite: REE mineralization, fractional crystallization, hydrothermal remobilization and feldspar-fluid interaction (2021).
- Recent experimental and thermodynamic studies of REE-HFSE mineralization will be incorporated as the project develops.

## License

MIT License.
